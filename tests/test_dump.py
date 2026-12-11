from __future__ import annotations

from astToolkit import dump, Make
from tests import assertEqualTo
import pytest

@pytest.mark.parametrize('annotate_fields, show_empty, expected', (
	pytest.param(True, False, "ast.If({prefix}test=ast.Name(id='ready', ctx=ast.Load(){location})"
		'{separator}body=[{prefixNested}ast.Return()])', id='True-False')
	, pytest.param(True, True, "ast.If({prefix}test=ast.Name(id='ready', ctx=ast.Load(){location})"
		'{separator}body=[{prefixNested}ast.Return(value=None)]{separator}orelse=[])', id='True-True')
	, pytest.param(False, False, "ast.If({prefix}ast.Name('ready', ast.Load(){location})"
		'{separator}[{prefixNested}ast.Return()])', id='False-False')
	, pytest.param(False, True, "ast.If({prefix}ast.Name('ready', ast.Load(){location})"
		'{separator}[{prefixNested}ast.Return(None)]{separator}[])', id='False-True')
))
@pytest.mark.parametrize('include_attributes, location', ((False, ''), (True, ', lineno=7')), ids=('False', 'True'))
@pytest.mark.parametrize('indent, prefix, prefixNested, separator', (
	pytest.param(None, '', '', ', ', id='None')
	, pytest.param(2, '\n  ', '\n    ', ',\n  ', id='2')
	, pytest.param('\t', '\n\t', '\n\t\t', ',\n\t', id='tab')
))
def test_dump(
	annotate_fields: bool, include_attributes: bool, indent: int | str | None, show_empty: bool
	, location: str, prefix: str, prefixNested: str, separator: str, expected: str
) -> None:
	"""Use hand-derived strings based on the `dump` docstring and the AST field order.

	(AI generated docstring)
	"""
	node = Make.If(Make.Name('ready', lineno=7), [Make.Return()])
	assertEqualTo(
		dump(node, annotate_fields, include_attributes, indent=indent, show_empty=show_empty)
		, expected.format(location=location, prefix=prefix, prefixNested=prefixNested, separator=separator)
		, dump.__name__, node, annotate_fields, include_attributes, indent=indent, show_empty=show_empty
	)
