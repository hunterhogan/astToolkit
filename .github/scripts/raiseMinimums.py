# /// script
# requires-python = ">=3.13"
# dependencies = ["packaging", "tomlkit", "urllib3", "uv"]
# ///
"""Raise each minimum version in `pyproject.toml` that fails the project's tests.

The `raise-minimums` job of `dependencyTests.yml` runs this script in the root of the repository. Each
section that fails with its lowest direct versions gets each requirement searched alone, with the
newest versions of the others, for the oldest release that passes. The script changes `pyproject.toml`
in place and commits nothing.

Contents
--------
Classes
	ReleaseFile
		Describe one file of a release on PyPI.
	Section
		Hold one list of requirements of `pyproject.toml` and the arguments that resolve it.

Releases on PyPI
	findReleases
		List the versions on PyPI that a requirement allows and that an installer can use.
	getReleases
		Get every release of one package from the JSON API of PyPI.
	isInstallable吗
		Tell whether a release on PyPI has at least one file that an installer can use.

Sections of `pyproject.toml`
	findSections
		List each section of requirements in `pyproject.toml`.
	getPython
		Get the lowest version of Python that a `requires-python` value allows.
	getRequirements
		Parse the requirements of a section.
	isText吗
		Tell whether an item of a list of requirements is text.
	makeSection
		Make the `Section` of one extra or one dependency group.

uv
	getPinned
		Get the name and the version of a pinned requirement.
	resolveSection
		Resolve the requirements of a section with `uv pip compile`.

Tests
	succeeds吗
		Tell whether a command succeeds in the repository.
	testSection
		Tell whether the tests of the project pass with one resolution of a section.

Minimums
	findMinimum
		Find the oldest release of a requirement with which the tests pass.
	raiseMinimum
		Raise the minimum of one requirement to the oldest release with which the tests pass.
	raiseProjectMinimums
		Raise each minimum in `pyproject.toml` that fails the tests of the project.
	raiseSectionMinimums
		Raise each minimum of a section that fails the tests, and tell whether the section passes.
"""
from __future__ import annotations

from bisect import bisect_left
from collections import deque
from functools import cache, partial
from itertools import chain, compress, repeat, starmap
from operator import attrgetter, itemgetter
from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet
from packaging.utils import canonicalize_name
from packaging.version import Version
from pathlib import Path
from typing import NamedTuple, TYPE_CHECKING, TypedDict
#pyrefly: ignore[missing-import]  # ty: ignore[import-not-found]  #=SIN= Expected in test environment.
from uv import find_uv_bin  # deptry: ignore[DEP001]
import logging
import os
import re as regex
#ruff: ignore[suspicious-subprocess-import] #=SIN= uv, pip, and pytest.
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
	"""Describe one file of a release on PyPI.

	(AI generated docstring)

	The JSON API of PyPI describes each file of each release with many fields. The script reads only
	the field `yanked` of each file.

	Attributes
	----------
	yanked : bool
		`True` when the maintainer yanked the file from PyPI, so that an installer skips the file.
	"""

	yanked: bool

class Section(NamedTuple):
	"""Hold one list of requirements of `pyproject.toml` and the arguments that resolve it.

	(AI generated docstring)

	A section is one list of requirements that the script resolves, tests, and changes on its own. The
	list is `dependencies` of `[project]`, `requires` of `[build-system]`, one extra of
	`[project.optional-dependencies]`, or one group of `[dependency-groups]`.

	Attributes
	----------
	label : str
		The name of the section in messages, such as `dependencies`, `buildSystem`, `extra-plot`, or
		`group-testing`.
	boxOfRequirement : MutableSequence[str]
		The requirements of the section, as the array in the document of `pyproject.toml`. A change to
		an item changes the document. An item of a dependency group can also be a table that includes
		another group, such as `{include-group = "testing"}`.
	python : Version
		The lowest version of Python of the section.
	boxOfArgumentUv : tuple[str, ...]
		The arguments with which `uv pip compile` reads the requirements of the section. For an extra
		or a group, the arguments are `pyproject.toml`, `--extra` or `--group`, and the name. For
		`buildSystem`, the argument `-` makes `uv pip compile` read the requirements from its standard
		input.
	"""

	label: str
	boxOfRequirement: MutableSequence[str]
	python: Version
	boxOfArgumentUv: tuple[str, ...]

def isInstallable吗(boxOfReleaseFile: Iterable[ReleaseFile]) -> bool:
	"""Tell whether a release on PyPI has at least one file that an installer can use.

	(AI generated docstring)

	An installer skips each file that its maintainer yanked from PyPI. A release whose files are all
	yanked therefore cannot be installed, and neither can a release without files.

	Parameters
	----------
	boxOfReleaseFile : Iterable[ReleaseFile]
		The files of one release.

	Returns
	-------
	installable吗 : bool
		`True` when at least one file of the release is not yanked.
	"""
	return not all(map(itemgetter('yanked'), boxOfReleaseFile))

@cache
def getReleases(name: NormalizedName) -> dict[str, list[ReleaseFile]]:
	"""Get every release of one package from the JSON API of PyPI.

	(AI generated docstring)

	You get each release of the package `name` and the files of each release. The script asks PyPI
	once for each package and reuses the answer for the rest of the run.

	Parameters
	----------
	name : NormalizedName
		The normalized name of the package on PyPI.

	Returns
	-------
	lookupReleases : dict[str, list[ReleaseFile]]
		The files of each release, keyed by the version text of the release.
	"""
	return urllib3.request('GET', f"https://pypi.org/pypi/{name}/json").json()['releases']

def findReleases(requirement: Requirement) -> tuple[Version, ...]:
	"""List the versions on PyPI that a requirement allows and that an installer can use.

	(AI generated docstring)

	You get each version of the package of `requirement` that satisfies the specifiers of
	`requirement`. The list leaves out each pre-release and each release that `isInstallable吗`
	rejects.

	Parameters
	----------
	requirement : Requirement
		A requirement from `pyproject.toml`, such as `numpy>=2.0`.

	Returns
	-------
	boxOfRelease : tuple[Version, ...]
		The allowed versions, in the order in which PyPI lists them.
	"""
	lookupReleases: dict[str, list[ReleaseFile]] = getReleases(canonicalize_name(requirement.name))
	return tuple(map(Version, requirement.specifier.filter(compress(lookupReleases, map(isInstallable吗, lookupReleases.values()))
		, prereleases=False)))

def getPython(requiresPython: str) -> Version:
	"""Get the lowest version of Python that a `requires-python` value allows.

	(AI generated docstring)

	You get the version of the first specifier in `requiresPython`. That version is the lowest version
	of Python only when the first specifier sets the lower bound, as `>=3.12` does in `>=3.12,<4`.

	Parameters
	----------
	requiresPython : str
		The value of a `requires-python` field, such as `>=3.12`.

	Returns
	-------
	python : Version
		The version of the first specifier in `requiresPython`.
	"""
	return Version(next(iter(SpecifierSet(requiresPython))).version)

def makeSection(kind: str, lookupPython: Mapping[str, Version], python: Version, name: str
		, boxOfRequirement: MutableSequence[str]) -> Section:
	"""Make the `Section` of one extra or one dependency group.

	(AI generated docstring)

	`uv pip compile` resolves the section from `pyproject.toml` with the argument `--extra` or
	`--group` and `name`. The label of the section joins `kind` and `name`, such as `group-testing`. A
	dependency group can set its own lowest version of Python in `[tool.uv.dependency-groups]`, and
	`lookupPython` holds those versions. Each other section gets `python`.

	Parameters
	----------
	kind : {'extra', 'group'}
		The kind of section: `'extra'` for an extra of `[project.optional-dependencies]`, and
		`'group'` for a group of `[dependency-groups]`.
	lookupPython : Mapping[str, Version]
		The lowest version of Python of each section that sets its own, keyed by the name of the
		section.
	python : Version
		The lowest version of Python of the project.
	name : str
		The name of the extra or the dependency group.
	boxOfRequirement : MutableSequence[str]
		The requirements of the section, as the array in the document of `pyproject.toml`.

	Returns
	-------
	section : Section
		The section of the extra or the dependency group.
	"""
	return Section(f"{kind}-{name}", boxOfRequirement, lookupPython.get(name, python), ('pyproject.toml', f"--{kind}", name))

def findSections(pyproject: TOMLDocument) -> tuple[Section, ...]:
	"""List each section of requirements in `pyproject.toml`.

	(AI generated docstring)

	You get the sections in a fixed order: `dependencies` from `[project]`, `buildSystem` from
	`[build-system]`, each extra from `[project.optional-dependencies]`, and each group from
	`[dependency-groups]`. The first two sections are always present, and each of them has no
	requirements when `pyproject.toml` lacks its list. Each other section holds the array of
	`pyproject`, so a change to a requirement of the section changes `pyproject`.

	Parameters
	----------
	pyproject : TOMLDocument
		The document of `pyproject.toml`.

	Returns
	-------
	boxOfSection : tuple[Section, ...]
		The sections of `pyproject.toml`, with `dependencies` first and `buildSystem` second.
	"""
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
	"""Tell whether an item of a list of requirements is text.

	(AI generated docstring)

	A dependency group can include another group with a table, such as `{include-group = "testing"}`.
	Such an item is not a requirement, so the script skips each item that is not text.

	Parameters
	----------
	item : object
		An item of a list of requirements.

	Returns
	-------
	text吗 : bool
		`True` when `item` is a `str`. A type checker then treats `item` as a `str`.
	"""
	return isinstance(item, str)

def getRequirements(section: Section) -> tuple[Requirement, ...]:
	"""Parse the requirements of a section.

	(AI generated docstring)

	You get a `Requirement` for each text item of the section. A table that includes another group
	gives no `Requirement`.

	Parameters
	----------
	section : Section
		The section to parse.

	Returns
	-------
	boxOfRequirement : tuple[Requirement, ...]
		The requirements of the section, in the order of the section.
	"""
	return tuple(map(Requirement, filter(isText吗, section.boxOfRequirement)))

def getPinned(requirement: Requirement) -> tuple[NormalizedName, Version]:
	"""Get the name and the version of a pinned requirement.

	(AI generated docstring)

	`uv pip compile` writes each package that it resolves as a pinned requirement, such as
	`numpy==2.3.1`. You get the normalized name of the package and the version of the first specifier.

	Parameters
	----------
	requirement : Requirement
		A pinned requirement from the output of `uv pip compile`.

	Returns
	-------
	pinned : tuple[NormalizedName, Version]
		The normalized name of the package and its pinned version.
	"""
	return canonicalize_name(requirement.name), Version(next(iter(requirement.specifier)).version)

def resolveSection(pathRepository: Path, nameProject: NormalizedName, boxOfConstraint: Iterable[str], section: Section
		, *arguments: str) -> subprocess.CompletedProcess[str]:
	"""Resolve the requirements of a section with `uv pip compile`.

	(AI generated docstring)

	You can resolve `section` for the lowest version of Python of `section`, within the limits of
	`boxOfConstraint`. A group can contain an extra of its own project, so the resolution takes the
	project from `pathRepository`, because `uv pip compile` would otherwise get the project from PyPI.
	The output leaves out the project and lists each other package as a pinned requirement, such as
	`numpy==2.3.1`.

	Parameters
	----------
	pathRepository : Path
		The root of the repository of the project.
	nameProject : NormalizedName
		The normalized name of the project.
	boxOfConstraint : Iterable[str]
		The constraints of the resolution, such as `numpy==2.0.0`.
	section : Section
		The section to resolve.
	*arguments : str
		More arguments for `uv pip compile`, such as `--resolution=highest`.

	Returns
	-------
	result : subprocess.CompletedProcess[str]
		The result of `uv pip compile`. The return code is 0 when the resolution succeeds, and the
		standard output holds the resolution.
	"""
	with tempfile.TemporaryDirectory() as pathTemporary:
		pathFilenameConstraints: Path = Path(pathTemporary, 'constraints.txt')
		pathFilenameConstraints.write_text('\n'.join(boxOfConstraint), encoding='utf-8')
		pathFilenameOverrides: Path = Path(pathTemporary, 'overrides.txt')
		pathFilenameOverrides.write_text(f"{nameProject} @ {pathRepository.resolve().as_uri()}", encoding='utf-8')
		return subprocess.run((find_uv_bin(), 'pip', 'compile', *section.boxOfArgumentUv, '--python-version', str(section.python)
			, '--constraints', os.fspath(pathFilenameConstraints), '--overrides', os.fspath(pathFilenameOverrides)
			, '--no-emit-package', nameProject, '--no-annotate', '--no-header', '--quiet', *arguments)
			, capture_output=True, check=False, cwd=pathRepository, encoding='utf-8'
			, input='\n'.join(map(str, getRequirements(section))))

def succeeds吗(pathRepository: Path, pathScripts: str, arguments: tuple[str, ...]) -> bool:
	"""Tell whether a command succeeds in the repository.

	(AI generated docstring)

	You can run a command in `pathRepository` with the commands of a test environment first on
	`PATH`. A command such as `tombi` is then the command of the test environment, not the command of
	the runner. When the command fails, the script logs its return code and the end of its output at
	the level `DEBUG`.

	Parameters
	----------
	pathRepository : Path
		The folder in which the command runs.
	pathScripts : str
		The folder of the commands of the test environment.
	arguments : tuple[str, ...]
		The command and its arguments.

	Returns
	-------
	success吗 : bool
		`True` when the return code of the command is 0.
	"""
	result: subprocess.CompletedProcess[str] = subprocess.run(arguments, capture_output=True, check=False, cwd=pathRepository
		, encoding='utf-8', errors='replace', env=os.environ | {'PATH': os.pathsep.join((pathScripts, os.environ['PATH']))})
	if result.returncode != 0:
		message: str = f"I received `{result.returncode = }` from `{arguments = }`: {(result.stdout + result.stderr)[-2000:]}"
		logger.debug(message)
	return result.returncode == 0

def testSection(pathRepository: Path, nameProject: NormalizedName, sectionTesting: tuple[str, ...], sectionBuild: Section
		, section: Section, resolution: str, *boxOfConstraint: str) -> bool:
	"""Tell whether the tests of the project pass with one resolution of a section.

	(AI generated docstring)

	You can test `section` in a new virtual environment with the lowest version of Python of
	`section`. First, `uv pip compile` resolves `section` and the build requirements in `sectionBuild`
	with the strategy `resolution` and the constraints `boxOfConstraint`. Next, pip builds the project
	with the resolved build requirements and installs it in editable mode. Then pip installs the
	resolution of `section` without resolving it again, because uv pins each Git dependency to a
	commit, and pip refuses that pin when another package asks for the repository by branch. After
	that, pip installs the packages that `sectionTesting` selects, within the versions of the
	resolution. Finally, `pip check` must find no conflicts, and pytest must pass when the repository
	has a file `test_*.py`. The test stops at the first step that fails.

	Parameters
	----------
	pathRepository : Path
		The root of the repository of the project.
	nameProject : NormalizedName
		The normalized name of the project.
	sectionTesting : tuple[str, ...]
		More arguments for `pip install` that select the packages of the tests, such as
		`('--group', 'testing')`.
	sectionBuild : Section
		The build requirements of the project.
	section : Section
		The section to test.
	resolution : str
		A resolution strategy of `uv pip compile`. The strategy `'lowest-direct'` chooses the lowest
		version that each requirement allows, and the strategy `'highest'` chooses the newest version
		of each package.
	*boxOfConstraint : str
		The constraints of the resolution, such as `numpy==2.0.0`.

	Returns
	-------
	success吗 : bool
		`True` when every step succeeds.
	"""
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
		boxOfInstallTesting: tuple[tuple[str, ...], ...] = ((python, '-m', 'pip', 'install', '--constraint'
			, os.fspath(pathFilenameSection), *sectionTesting),) * any(sectionTesting)
		return all(map(partial(succeeds吗, pathRepository, pathScripts), (
			(find_uv_bin(), 'venv', '--allow-existing', '--seed', '--python', str(section.python), pathTemporary)
			, (python, '-m', 'pip', 'install', 'pip>=25.3')
			, (python, '-m', 'pip', 'install', '--no-deps', '--build-constraint', os.fspath(pathFilenameBuild), '--editable', '.')
			, (python, '-m', 'pip', 'install', '--no-deps', '--requirement', os.fspath(pathFilenameSection))
			, *boxOfInstallTesting
			, (python, '-m', 'pip', 'check')
			, *boxOfPytest)))

def findMinimum(testRelease: Callable[[str], bool], lookupNewest: dict[NormalizedName, Version], requirement: Requirement) -> str:
	"""Find the oldest release of a requirement with which the tests pass.

	(AI generated docstring)

	You can search the releases that `requirement` allows, up to the newest version in `lookupNewest`,
	for the oldest release that passes `testRelease`. When the oldest allowed release passes, the
	minimum of `requirement` needs no change. Otherwise, a binary search finds the oldest release that
	passes. The search presumes that each release after a passing release passes too, and it presumes
	without a test that the newest release passes.

	Parameters
	----------
	testRelease : Callable[[str], bool]
		The test of one release, which receives a constraint such as `numpy==2.0.0`.
	lookupNewest : dict[NormalizedName, Version]
		The newest version of each package in the resolution of the section.
	requirement : Requirement
		The requirement to search.

	Returns
	-------
	minimum : str
		The version text of the oldest release that passes. The text is empty when the oldest allowed
		release passes or when `requirement` allows no release.
	"""
	name: NormalizedName = canonicalize_name(requirement.name)
	boxOfRelease: tuple[Version, ...] = tuple(sorted(filter(lookupNewest[name].__ge__, findReleases(requirement))))
	boxOfConstraint: tuple[str, ...] = tuple(map(f"{name}=={{}}".format, boxOfRelease))
	if not boxOfRelease or testRelease(boxOfConstraint[0]):
		return ''
	return str(boxOfRelease[bisect_left(boxOfConstraint, x=True, lo=1, hi=len(boxOfConstraint) - 1, key=testRelease)])

def raiseMinimum(testRelease: Callable[[str], bool], lookupNewest: dict[NormalizedName, Version], boxOfRequirement: MutableSequence[str]
		, 次: int) -> None:
	"""Raise the minimum of one requirement to the oldest release with which the tests pass.

	(AI generated docstring)

	You can change item `次` of `boxOfRequirement` in place. The script changes only a requirement that
	has a `>=` specifier and whose package is in `lookupNewest`. It skips, for example, a requirement
	whose environment marker excludes the lowest version of Python of the section. The new text keeps
	the rest of the requirement, such as other specifiers and markers, and replaces only the version
	of the first `>=` specifier with the version that `findMinimum` finds. The script logs each
	requirement that it raises.

	Parameters
	----------
	testRelease : Callable[[str], bool]
		The test of one release, which receives a constraint such as `numpy==2.0.0`.
	lookupNewest : dict[NormalizedName, Version]
		The newest version of each package in the resolution of the section.
	boxOfRequirement : MutableSequence[str]
		The requirements of a section. A change to an item changes the document of `pyproject.toml`.
	次 : int
		The index of the requirement in `boxOfRequirement`.
	"""
	item: object = boxOfRequirement[次]
	if not isText吗(item):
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
	"""Raise each minimum of a section that fails the tests, and tell whether the section passes.

	(AI generated docstring)

	You can raise the minimums of `section` until the tests pass with the lowest direct versions: the
	lowest version that each requirement allows, with the newest versions of the other packages. When
	the tests pass with the lowest direct versions, the script changes nothing. When the tests also
	fail with the newest versions, no minimum can fix the section, so the script logs an error and
	changes nothing.

	Otherwise, the script raises each requirement of `section` and of `sectionBuild` with
	`raiseMinimum`, which tests the requirement alone, with the newest versions of the other packages.
	The script then writes `pyproject` to `pyproject.toml`, because the tests of the next sections
	resolve the file and must see the new minimums. Finally, the script tests `section` with the
	lowest direct versions again and logs an error when the tests still fail.

	Parameters
	----------
	pathRepository : Path
		The root of the repository of the project.
	pyproject : TOMLDocument
		The document of `pyproject.toml`, which holds the requirements of `section` and
		`sectionBuild`.
	nameProject : NormalizedName
		The normalized name of the project.
	sectionBuild : Section
		The build requirements of the project.
	section : Section
		The section to raise.

	Returns
	-------
	success吗 : bool
		`True` when the tests of `section` pass with the lowest direct versions.
	"""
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
	(pathRepository / 'pyproject.toml').write_text(tomlkit.dumps(pyproject), encoding='utf-8', newline='')

	success吗: bool = test('lowest-direct')
	if not success吗:
		message = f"I raised the minimums of `{section.label = }` of `{nameProject = }`, but they still fail together."
		logger.error(message)
	return success吗

def raiseProjectMinimums(pathRepository: Path) -> bool:
	"""Raise each minimum in `pyproject.toml` that fails the tests of the project.

	(AI generated docstring)

	You can raise the minimums of each section of `pyproject.toml` in the root of `pathRepository`
	with `raiseSectionMinimums`, in the order of `findSections`. The build requirements have no test
	of their own, because the test of each section builds the project, so the script raises them
	together with each section that fails. The script raises every section, even after a section
	fails.

	Parameters
	----------
	pathRepository : Path
		The root of the repository of the project.

	Returns
	-------
	success吗 : bool
		`True` when the tests of every section pass with the lowest direct versions.
	"""
	pyproject: TOMLDocument = tomlkit.parse((pathRepository / 'pyproject.toml').read_text(encoding='utf-8', newline=''))
	sectionDependencies, sectionBuild, *boxOfSection = findSections(pyproject)
	return all(tuple(map(partial(raiseSectionMinimums, pathRepository, pyproject
		, canonicalize_name(pyproject['project']['name']), sectionBuild), (sectionDependencies, *boxOfSection))))

if __name__ == '__main__':
	logging.basicConfig(format='%(levelname)s %(message)s', level=logging.INFO)
	sys.exit(not raiseProjectMinimums(Path.cwd()))
