"""`parseLogicalPath2astModule` must parse the source that the import system finds for the logical path, so the expected value
parses the file at the module's spec origin with `ast.parse`, the parser that its docstring names through `Parameters_astParse`.

Expected text from `write_astModule` is hand-derived from its docstring and the docstring of `hunterMakesPy.kitFilesystem.writePython`:
`ruff` removes every unused import unless `keepImportsUnused`, and indents with tabs both here and in a directory without Ruff settings,
and `isort` sorts imports alphabetically with one line after them and, through `hunterMakesPy.kitFilesystem.settings_isortDEFAULT`,
adds `from __future__ import annotations` to source that keeps at least one import."""
from __future__ import annotations

from astToolkit import Make
from astToolkit.filesystem import parseLogicalPath2astModule, write_astModule
from importlib.util import find_spec
from io import StringIO
from pathlib import Path
from tests import assert_astCompare, assertEqualTo, messageTestFailure
from typing import TYPE_CHECKING
import ast
import pytest

if TYPE_CHECKING:
	from hunterMakesPy import identifierDotAttribute

@pytest.mark.parametrize('type_comments', [False, True])
@pytest.mark.parametrize('logicalPath, package', [
	pytest.param('ast', None, id='ast')
	, pytest.param('pathlib', None, id='pathlib')
	, pytest.param('tests.dataSamples.sampleModuleForParsing', None, id='sampleModuleForParsing')
	, pytest.param('.sampleModuleForParsing', 'tests.dataSamples', id='sampleModuleForParsingRelative')
])
def test_parseLogicalPath2astModule(logicalPath: identifierDotAttribute, package: str | None, type_comments: bool) -> None:
	expected: ast.Module = ast.parse(
		Path(find_spec(logicalPath, package).origin).read_text(encoding='utf-8'), type_comments=type_comments)  # pyright: ignore[reportArgumentType, reportOptionalMemberAccess] # ty: ignore[invalid-argument-type, missing-union-attribute]
	assert_astCompare(parseLogicalPath2astModule(logicalPath, package, type_comments=type_comments), expected
		, parseLogicalPath2astModule.__name__, logicalPath, package, type_comments=type_comments)

markParametrizeWrite_astModule: pytest.MarkDecorator = pytest.mark.parametrize('astModule, keepImportsUnused, expected', [
	pytest.param(Make.Module([Make.FunctionDef(name='north', body=[Make.Return(Make.Constant(610))])]), False
		, 'def north():\n\treturn 610\n', id='importsNone-False')
	, pytest.param(ast.parse('import sys\nimport ast\n\ndef north():\n    return (ast, sys)'), False
		, 'from __future__ import annotations\n\nimport ast\nimport sys\n\ndef north():\n\treturn (ast, sys)\n', id='importsUnsorted-False')
	, pytest.param(ast.parse('import os\nimport north\n\ndef south():\n    return 610'), False
		, 'def south():\n\treturn 610\n', id='importsUnused-False')
	, pytest.param(ast.parse('import os\nimport north\n\ndef south():\n    return 610'), True
		, 'from __future__ import annotations\n\nimport north\nimport os\n\ndef south():\n\treturn 610\n', id='importsUnused-True')
	, pytest.param(ast.parse('north = 610\n"Meters above the sea.\\n\\nMeasured in 1987.\\n"'), False
		, 'north = 610\n"""Meters above the sea.\n\nMeasured in 1987.\n"""\n', id='stringAfterAssignment-False')
	, pytest.param(ast.parse('class Tide:\n    south: int\n    "Meters below the sea.\\n\\n\\tMeasured in 1597.\\n\\t"'), False
		, 'class Tide:\n\tsouth: int\n\t"""Meters below the sea.\n\n\tMeasured in 1597.\n\t"""\n', id='stringAfterField-False')
	, pytest.param(ast.parse('def south():\n    north()\n    "Meters below the sea."\n    return 610'), False
		, 'def south():\n\tnorth()\n\t"""Meters below the sea."""\n\treturn 610\n', id='stringInFunction-False')
	, pytest.param(ast.parse('north = 610\n"Meters above the sea.\\n\\nSaved in C:\\\\north.\\n"'), False
		, 'north = 610\n"""Meters above the sea.\n\nSaved in C:\\\\north.\n"""\n', id='stringContainsBackslash-False')
	, pytest.param(ast.parse('north = 610\n\'Meters above the sea, named "north"\''), False
		, 'north = 610\n\'\'\'Meters above the sea, named "north"\'\'\'\n', id='stringEndsWithQuote-False')
	, pytest.param(ast.parse('north = 610\n\'Named """north""", in meters above the sea.\''), False
		, 'north = 610\n\'\'\'Named """north""", in meters above the sea.\'\'\'\n', id='stringContainsQuotesTriple-False')
	, pytest.param(ast.parse('north = "Meters above the sea.\\n\\nMeasured in 1987.\\n"'), False
		, "north = 'Meters above the sea.\\n\\nMeasured in 1987.\\n'\n", id='stringAssigned-False')
], indirect=['astModule'])

@markParametrizeWrite_astModule
def test_write_astModule(pathFilename: Path, astModule: ast.Module, keepImportsUnused: bool, expected: str) -> None:
	destination: Path | object = write_astModule(astModule, pathFilename, keepImportsUnused=keepImportsUnused)
	assertEqualTo((destination, type(destination)), (pathFilename, type(pathFilename)), write_astModule.__name__, pathFilename
		, keepImportsUnused=keepImportsUnused)
	assertEqualTo(pathFilename.read_text(encoding='utf-8'), expected, write_astModule.__name__, pathFilename, keepImportsUnused=keepImportsUnused)

@markParametrizeWrite_astModule
def test_write_astModuleStream(astModule: ast.Module, keepImportsUnused: bool, expected: str) -> None:
	pathFilename: StringIO = StringIO()
	destination: object = write_astModule(astModule, pathFilename, keepImportsUnused=keepImportsUnused)
	assert destination is pathFilename, messageTestFailure(destination, pathFilename, write_astModule.__name__, pathFilename
		, keepImportsUnused=keepImportsUnused)
	assertEqualTo(pathFilename.getvalue(), expected, write_astModule.__name__, pathFilename, keepImportsUnused=keepImportsUnused)
