from __future__ import annotations

from astToolkit import dump
from hunterMakesPy.tests import messageTestFailure
from typing import TYPE_CHECKING
import ast

if TYPE_CHECKING:
	from typing import Any

def assert_astCompare(actual: ast.AST, expected: ast.AST, function: str, *arguments: Any, **keywordArguments: Any) -> None:
	"""Assert that `ast.compare` finds `actual` and `expected` structurally equal, with a message that reads as the call."""
	assert ast.compare(actual, expected), messageTestFailure(dump(actual), dump(expected), function, *arguments, **keywordArguments)
