"""Raise each minimum version in `pyproject.toml` that fails the project's tests.

The `raise-minimums` job of `dependencyTests.yml` runs this script in the root of the repository. Each section
that fails with its lowest direct versions gets each requirement searched alone, with the newest versions of the
others, for the oldest release that passes. The script changes `pyproject.toml` in place and commits nothing.
"""
from __future__ import annotations

from bisect import bisect_left
from collections import deque
from functools import cache, partial
from itertools import chain, filterfalse, repeat, starmap
from operator import attrgetter, itemgetter
from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet
from packaging.utils import canonicalize_name
from packaging.version import Version
from pathlib import Path
from typing import NamedTuple, TYPE_CHECKING, TypedDict
import logging
import os
import re as regex
#=SIN= `subprocess`: each test needs its own virtual environment, so uv, pip, and pytest must run as commands.
# ruff: ignore[suspicious-subprocess-import]
import subprocess
import sys
import sysconfig
import tempfile
import tomlkit
import urllib3

if TYPE_CHECKING:
	from collections.abc import Callable, Iterable, Mapping, MutableSequence
	from packaging.utils import NormalizedName
	from tomlkit import TOMLDocument
	from typing import TypeIs

logger: logging.Logger = logging.getLogger(__name__)

class ReleaseFile(TypedDict):
	upload_time: str
	yanked: bool

class Section(NamedTuple):
	label: str
	boxOfRequirement: MutableSequence[str]
	python: Version
	boxOfArgumentUv: tuple[str, ...]

#================== Releases on PyPI ==============================================================

def getDateRelease(boxOfReleaseFile: Iterable[ReleaseFile]) -> str:
	return min(map(itemgetter('upload_time'), filterfalse(itemgetter('yanked'), boxOfReleaseFile)), default='')

@cache
def getReleases(name: NormalizedName) -> dict[str, list[ReleaseFile]]:
	return urllib3.request('GET', f"https://pypi.org/pypi/{name}/json").json()['releases']

def findReleases(requirement: Requirement) -> tuple[Version, ...]:
	lookupReleases: dict[str, list[ReleaseFile]] = getReleases(canonicalize_name(requirement.name))
	lookupDate: dict[str, str] = dict(zip(lookupReleases, map(getDateRelease, lookupReleases.values()), strict=True))
	return tuple(map(Version, requirement.specifier.filter(filter(lookupDate.get, lookupDate), prereleases=False)))

#================== Sections of `pyproject.toml` ==================================================

def getPython(requiresPython: str) -> Version:
	return Version(next(iter(SpecifierSet(requiresPython))).version)

def makeSection(kind: str, lookupPython: Mapping[str, Version], python: Version, name: str
		, boxOfRequirement: MutableSequence[str]) -> Section:
	return Section(f"{kind}-{name}", boxOfRequirement, lookupPython.get(name, python), ('pyproject.toml', f"--{kind}", name))

def findSections(pyproject: TOMLDocument) -> tuple[Section, ...]:
	project = pyproject['project']
	python: Version = getPython(project['requires-python'])
	lookupGroup = pyproject.get('tool', {}).get('uv', {}).get('dependency-groups', {})
	lookupPython: dict[str, Version] = dict(zip(lookupGroup
		, map(getPython, map(itemgetter('requires-python'), lookupGroup.values())), strict=True))
	return (Section('dependencies', project.get('dependencies', []), python, ('pyproject.toml',))
		, Section('buildSystem', pyproject.get('build-system', {}).get('requires', []), python, ('-',))
		, *starmap(partial(makeSection, 'extra', {}, python), project.get('optional-dependencies', {}).items())
		, *starmap(partial(makeSection, 'group', lookupPython, python), pyproject.get('dependency-groups', {}).items()))

def isText吗(item: object) -> TypeIs[str]:
	return isinstance(item, str)

def getRequirements(section: Section) -> tuple[Requirement, ...]:
	return tuple(map(Requirement, filter(isText吗, section.boxOfRequirement)))

#================== uv ============================================================================

def getPinned(requirement: Requirement) -> tuple[NormalizedName, Version]:
	return canonicalize_name(requirement.name), Version(next(iter(requirement.specifier)).version)

def resolveSection(pathRepository: Path, nameProject: NormalizedName, boxOfConstraint: Iterable[str], section: Section
		, *arguments: str) -> subprocess.CompletedProcess[str]:
	with tempfile.TemporaryDirectory() as pathTemporary:
		pathFilenameConstraints: Path = Path(pathTemporary, 'constraints.txt')
		pathFilenameConstraints.write_text('\n'.join(boxOfConstraint), encoding='utf-8')
		# A group can contain an extra of its own project, which uv would otherwise get from PyPI.
		pathFilenameOverrides: Path = Path(pathTemporary, 'overrides.txt')
		pathFilenameOverrides.write_text(f"{nameProject} @ {pathRepository.resolve().as_uri()}", encoding='utf-8')
		# ruff: ignore[start-process-with-partial-path]
		return subprocess.run(('uv', 'pip', 'compile', *section.boxOfArgumentUv, '--python-version', str(section.python)
			, '--constraints', os.fspath(pathFilenameConstraints), '--overrides', os.fspath(pathFilenameOverrides)
			, '--no-emit-package', nameProject, '--no-annotate', '--no-header', '--quiet', *arguments)
			, capture_output=True, check=False, cwd=pathRepository, encoding='utf-8'
			, input='\n'.join(map(str, getRequirements(section))))

#================== Tests =========================================================================

def succeeds吗(pathRepository: Path, pathScripts: str, arguments: tuple[str, ...]) -> bool:
	# The commands of the test environment, such as `tombi`, come before the runner's own.
	result: subprocess.CompletedProcess[str] = subprocess.run(arguments, capture_output=True, check=False, cwd=pathRepository
		, encoding='utf-8', errors='replace', env=os.environ | {'PATH': os.pathsep.join((pathScripts, os.environ['PATH']))})
	if result.returncode != 0:
		message: str = f"I received `{result.returncode = }` from `{arguments = }`: {(result.stdout + result.stderr)[-2000:]}"
		logger.debug(message)
	return result.returncode == 0

def testSection(pathRepository: Path, nameProject: NormalizedName, sectionTesting: tuple[str, ...], sectionBuild: Section
		, section: Section, resolution: str, *boxOfConstraint: str) -> bool:
	with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as pathTemporary:
		pathFilenameSection: Path = Path(pathTemporary, 'section.txt')
		pathFilenameBuild: Path = Path(pathTemporary, 'build.txt')
		pathScripts: str = sysconfig.get_path('scripts', 'venv', vars={'base': pathTemporary})
		python: str = os.fspath(Path(pathScripts, 'python'))
		if any(map(attrgetter('returncode'), map(partial(resolveSection, pathRepository, nameProject, boxOfConstraint)
				, (section, sectionBuild._replace(python=section.python)), (f"--resolution={resolution}",) * 2
				, (f"--output-file={pathFilenameSection}", f"--output-file={pathFilenameBuild}")))):
			return False
		boxOfPytest: tuple[tuple[str, ...], ...] = ((python, '-m', 'pytest'),) * any(pathRepository.rglob('test_*.py'))
		return all(map(partial(succeeds吗, pathRepository, pathScripts), (
			('uv', 'venv', '--allow-existing', '--seed', '--python', str(section.python), pathTemporary)
			, (python, '-m', 'pip', 'install', 'pip>=25.3')
			, (python, '-m', 'pip', 'install', '--no-deps', '--build-constraint', os.fspath(pathFilenameBuild), '--editable', '.')
			, (python, '-m', 'pip', 'install', '--requirement', os.fspath(pathFilenameSection), *sectionTesting)
			, (python, '-m', 'pip', 'check')
			, *boxOfPytest)))

#================== Minimums ======================================================================

def findMinimum(testRelease: Callable[[str], bool], lookupNewest: dict[NormalizedName, Version], requirement: Requirement) -> str:
	name: NormalizedName = canonicalize_name(requirement.name)
	boxOfRelease: tuple[Version, ...] = tuple(sorted(filter(lookupNewest[name].__ge__, findReleases(requirement))))
	boxOfConstraint: tuple[str, ...] = tuple(map(f"{name}=={{}}".format, boxOfRelease))
	if not boxOfRelease or testRelease(boxOfConstraint[0]):
		return ''
	return str(boxOfRelease[bisect_left(boxOfConstraint, x=True, lo=1, hi=len(boxOfConstraint) - 1, key=testRelease)])

def raiseMinimum(testRelease: Callable[[str], bool], lookupNewest: dict[NormalizedName, Version], boxOfRequirement: MutableSequence[str]
		, 次: int) -> None:
	item: object = boxOfRequirement[次]
	if not isinstance(item, str):
		return
	requirement: Requirement = Requirement(item)
	if '>=' in map(attrgetter('operator'), requirement.specifier) and canonicalize_name(requirement.name) in lookupNewest:
		minimum: str = findMinimum(testRelease, lookupNewest, requirement)
		if minimum:
			boxOfRequirement[次] = regex.sub(r'>=\s*[^\s,;]+', f">={minimum}", item, count=1)
			message: str = f"I raised `{item}` to `{boxOfRequirement[次]}`."
			logger.info(message)

def raiseSectionMinimums(pathRepository: Path, pyproject: TOMLDocument, nameProject: NormalizedName, sectionBuild: Section
		, section: Section) -> bool:
	test: Callable[..., bool] = partial(testSection, pathRepository, nameProject
		, ('--group', 'testing') * ('testing' in pyproject.get('dependency-groups', {})), sectionBuild, section)
	if test('lowest-direct'):
		return True
	if not test('highest'):
		message: str = f"I did not raise the minimums of `{section.label = }` of `{nameProject = }`, because its newest versions fail too."
		logger.error(message)
		return False

	lookupNewest: dict[NormalizedName, Version] = dict(map(getPinned, filter(attrgetter('specifier'), map(Requirement
		, chain.from_iterable(map(str.splitlines, map(attrgetter('stdout'), map(partial(resolveSection, pathRepository, nameProject, ())
			, (section, sectionBuild._replace(python=section.python)), repeat('--resolution=highest')))))))))
	deque(starmap(partial(raiseMinimum, cache(partial(test, 'highest')), lookupNewest), chain(
		zip(repeat(section.boxOfRequirement), range(len(section.boxOfRequirement)))
		, zip(repeat(sectionBuild.boxOfRequirement), range(len(sectionBuild.boxOfRequirement))))), maxlen=0)
	# The tests of the next sections resolve the file, so they must see these minimums.
	(pathRepository / 'pyproject.toml').write_text(tomlkit.dumps(pyproject), encoding='utf-8', newline='')

	success吗: bool = test('lowest-direct')
	if not success吗:
		message = f"I raised the minimums of `{section.label = }` of `{nameProject = }`, but they still fail together."
		logger.error(message)
	return success吗

def raiseProjectMinimums(pathRepository: Path) -> bool:
	pyproject: TOMLDocument = tomlkit.parse((pathRepository / 'pyproject.toml').read_text(encoding='utf-8', newline=''))
	# `sectionBuild` has no test of its own, because each section's test builds the project.
	sectionDependencies, sectionBuild, *boxOfSection = findSections(pyproject)
	return all(tuple(map(partial(raiseSectionMinimums, pathRepository, pyproject
		, canonicalize_name(pyproject['project']['name']), sectionBuild), (sectionDependencies, *boxOfSection))))

if __name__ == '__main__':
	logging.basicConfig(format='%(levelname)s %(message)s', level=logging.INFO)
	sys.exit(not raiseProjectMinimums(Path.cwd()))
