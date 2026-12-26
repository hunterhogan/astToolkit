"""Read Python source into AST modules and write AST modules as formatted Python.

(AI generated docstring)

You can obtain an `ast.Module` (abstract syntax tree Module) from a UTF-8 source file or
an importable module, then write generated or transformed source to a file or text stream.
Parser options control grammar selection, type comments, and AST optimization.

Contents
--------
Functions
	parseLogicalPath2astModule
		Import a module and parse its available Python source.
	parsePathFilename2astModule
		Parse a UTF-8 Python source file without importing it.
	write_astModule
		Format Python source from an AST module and write it to a file or text stream.

Classes
	Parameters_astParse
		Describe optional parser settings for the source-reading functions.
"""

from __future__ import annotations

#=SIN= `_ast_unparse` is private: `ast.unparse` has no setting for the quotes of a string.
# ruff: ignore[import-private-name]
from _ast_unparse import Unparser  # pyrefly: ignore[missing-import]  # ty: ignore[import-not-found]
from hunterMakesPy.kitFilesystem import writePython
from inspect import getsource as inspect_getsource
from pathlib import Path
from typing import overload, override, TYPE_CHECKING
from typing_extensions import TypedDict
from Z0Z_tools import settingsDocstring
import ast
import importlib

if TYPE_CHECKING:
	from hunterMakesPy import identifierDotAttribute
	from os import PathLike
	from pathlib import PurePath
	from types import ModuleType
	from typing import Any, Literal, Unpack
	from Z0Z_tools import DocstringSettings
	import io

class Parameters_astParse(TypedDict, total=False, closed=True):
	"""Specify parser options for producing an `ast.Module` (Module).

	(AI generated docstring)

	You can use `Parameters_astParse` to annotate keyword arguments for
	`parseLogicalPath2astModule` and `parsePathFilename2astModule`. Every key is optional.
	The attribute defaults below apply when a key is omitted.

	Attributes
	----------
	mode : {'exec'} = 'exec'
		The parsing mode that produces an `ast.Module` (Module).
	type_comments : bool = False
		Whether to preserve `# type:` comments and collect `# type: ignore` (type ***ignore***)
		comments in `ast.Module.type_ignores`.
	feature_version : int | tuple[int, int] | None = None
		The Python grammar version to request. An integer selects a Python 3 minor version;
		a tuple specifies `(3, minor)`. `None` uses the running interpreter's grammar.
		The requested grammar is an approximation, not an exact older interpreter [1].
	optimize : {-1, 0, 1, 2} = -1
		The AST optimization level. `-1` and `0` produce an unoptimized tree; positive levels
		request an optimized tree [1], which can change or remove source constructs.

	See Also
	--------
	`parseLogicalPath2astModule`
		Parse an imported module with these options.
	`parsePathFilename2astModule`
		Parse a UTF-8 source file with these options.

	References
	----------
	[1] Python documentation, `ast.parse`.
		https://docs.python.org/3/library/ast.html#ast.parse
	"""
	mode: Literal['exec']
	type_comments: bool
	feature_version: int | tuple[int, int] | None
	optimize: Literal[-1, 0, 1, 2]

def parsePathFilename2astModule(pathFilename: PathLike[Any] | PurePath, **keywordArguments: Unpack[Parameters_astParse]) -> ast.Module:
	"""Parse a UTF-8 Python source file into an `ast.Module` (Module).

	(AI generated docstring)

	Parameters
	----------
	pathFilename : PathLike[Any] | PurePath
		The filesystem path of the Python source file to parse.
	keywordArguments : Unpack[Parameters_astParse]
		Optional parser settings. Omitted settings use the defaults documented in
		`Parameters_astParse`.

	Returns
	-------
	astModule : ast.Module
		The `ast.Module` (abstract syntax tree Module) representing the file's source code.

	See Also
	--------
	`Parameters_astParse`
		Inspect the accepted parser settings and their defaults.
	`parseLogicalPath2astModule`
		Parse a module identified by its import path.
	`write_astModule`
		Write an AST module as formatted Python source.
	"""
	return ast.parse(Path(pathFilename).read_text(encoding="utf-8"), **keywordArguments)

def parseLogicalPath2astModule(logicalPath: identifierDotAttribute, package: str | None = None, **keywordArguments: Unpack[Parameters_astParse]) -> ast.Module:
	"""Parse a module at a logical import path into an `ast.Module` (Module).

	(AI generated docstring)

	You can obtain the source tree of an importable Python module without locating its source
	file yourself. The module must have source code available to `inspect.getsource`.

	Parameters
	----------
	logicalPath : identifierDotAttribute
		The module's logical import path in dot notation.
	package : str | None = None
		The anchor package for a relative `logicalPath`. Supply `package` when
		`logicalPath` starts with a dot.
	keywordArguments : Unpack[Parameters_astParse]
		Optional parser settings. Omitted settings use the defaults documented in
		`Parameters_astParse`.

	Returns
	-------
	astModule : ast.Module
		The `ast.Module` (abstract syntax tree Module) representing the imported module's source.

	See Also
	--------
	`Parameters_astParse`
		Inspect the accepted parser settings and their defaults.
	`parsePathFilename2astModule`
		Read source directly from a file without importing the module.

	Module Import
	-------------
	Importing `logicalPath` can execute module-level code before the source is parsed.
	"""
	moduleImported: ModuleType = importlib.import_module(logicalPath, package)
	sourcePython: str = inspect_getsource(moduleImported)
	return ast.parse(sourcePython, **keywordArguments)

class _UnparserDocstring(Unparser):
	@override
	def visit_Expr(self, node: ast.Expr) -> None:  # pyrefly: ignore[bad-override]
		if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
			self._write_docstring(node.value)
		else:
			super().visit_Expr(node)

@overload
def write_astModule(astModule: ast.Module, pathFilename: PathLike[Any] | PurePath, *, keepImportsUnused: bool = False, settings: DocstringSettings = settingsDocstring) -> Path: ...
@overload
def write_astModule(astModule: ast.Module, pathFilename: io.TextIOBase, *, keepImportsUnused: bool = False, settings: DocstringSettings = settingsDocstring) -> io.TextIOBase: ...
def write_astModule(astModule: ast.Module, pathFilename: PathLike[Any] | PurePath | io.TextIOBase, *, keepImportsUnused: bool = False, settings: DocstringSettings = settingsDocstring) -> Path | io.TextIOBase:
	r"""Write an `ast.Module` (Module) as formatted Python source to a file or text stream.

	(AI generated docstring)

	You can write generated or transformed source in a consistent format.
	`hunterMakesPy.kitFilesystem.writePython` removes unused imports, formats the source with `ruff`,
	sorts imports with `isort`, and wraps and indents the docstrings. If any import remains, `isort`
	also adds `from __future__ import annotations` (see
	`hunterMakesPy.kitFilesystem.settings_isortDEFAULT`).

	Parameters
	----------
	astModule : ast.Module
		(Module) The source tree to convert and write.
	pathFilename : PathLike[Any] | PurePath | io.TextIOBase
		The destination file path or open text stream.
	keepImportsUnused : bool = False
		Whether to keep every import. Use `True` for a module that imports an object only so that
		something else can find the object, such as a pytest fixture.
	settings : DocstringSettings = settingsDocstring
		The `Z0Z_tools.DocstringSettings` with the width and the indentation of the docstrings.
		`writePython` receives `settings` as `settings_docstring`.

	Returns
	-------
	outputDestination : Path | io.TextIOBase
		The written `pathlib.Path` for a filesystem destination, or the supplied text stream.

	See Also
	--------
	`parsePathFilename2astModule`
		Read a Python source file into an AST module.
	`hunterMakesPy.kitFilesystem.writePython`
		Learn which unused imports remain.

	Strings in the Written Source
	-----------------------------
	A string that is a statement, such as a docstring or the description after an attribute of a
	class, is in triple quotes, and each new line in the string is a new line in the source. A string
	that is a value, such as in an assignment, stays on one line, and each new line is a `\n` escape.

	Usually, the triple quotes are three double quotation marks (`"`). If the string contains three
	double quotation marks in a row, or ends with a double quotation mark, the triple quotes are three
	single quotation marks (`'`) where possible. If the string contains both kinds of triple quotes,
	each new line is a `\n` escape, although the string is in triple quotes.

	`writePython` then wraps and indents each docstring, including the description after an attribute.
	It joins the lines of a paragraph, so a single new line in the string can become a space. A string
	that is a statement at another place in a function is not wrapped or indented.

	Source and Destination Changes
	------------------------------
	Missing source locations are filled in on `astModule` in place. An existing destination
	file is overwritten; text streams receive text at their current position.
	"""
	ast.fix_missing_locations(astModule)
	pythonSource: str = _UnparserDocstring().visit(astModule)
	return writePython(pythonSource, pathFilename, keepImportsUnused=keepImportsUnused, settings_docstring=settings)
