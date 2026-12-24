"""Automatically generated file, so changes may be overwritten."""

from __future__ import annotations

from types import EllipsisType
from typing import TypeVar as typing_TypeVar
from typing_extensions import TypedDict
import ast
import sys

type ast_ConstantValue = str | bytes | bool | complex | float | int | EllipsisType | None
type astASTattributes = ast.AST | ast_ConstantValue | list[ast.AST] | list[ast.AST | None] | list[str]
个 = typing_TypeVar('个', covariant=True)
"Generic `TypeVar` (Type ***Var***iable).\n\n(AI generated docstring)\n\nThe ideograph '个' (gè) means 'item', the generic measure word. Its decimal unicode is 20010.\n"
归个 = typing_TypeVar('归个', covariant=True)
"Generic `return` `TypeVar` (Type ***Var***iable).\n\n(AI generated docstring)\n\nThe ideograph '归个' (guīgè) means 'return item'. Its decimal unicode is 24402 and 20010. `归个` is often\npaired with `个` when the `return` type may differ from the parameter type.\n"
文件 = typing_TypeVar('文件', covariant=True)
"Dictionary key `TypeVar` (Type ***Var***iable).\n\n(AI generated docstring)\n\nThe ideograph '文件' (wénjiàn) means 'dictionary key'. Its decimal unicode is 25991 and 20214.\n"
文义 = typing_TypeVar('文义', covariant=True)
"Dictionary value `TypeVar` (Type ***Var***iable).\n\n(AI generated docstring)\n\nThe ideograph '文义' (wényì) means 'dictionary value'. Its decimal unicode is 25991 and 20041. `文义` is\noften paired with `文件` for dictionary type parameters.\n"
木 = typing_TypeVar('木', bound=ast.AST, covariant=True)
"`AST` `TypeVar` (Type ***Var***iable) bound to `ast.AST`.\n\n(AI generated docstring)\n\nThe ideograph '木' (mù) means 'tree', short for abstract syntax tree. Its decimal unicode is 26408.\nThis `covariant` `TypeVar` is bound to `ast.AST`, the base class for all AST nodes, and its\nsubclasses, `ast.alias`, `ast.arg`, `ast.arguments`, `ast.boolop`, `ast.cmpop`, `ast.comprehension`,\n`ast.excepthandler`, `ast.expr`, `ast.expr_context`, `ast.keyword`, `ast.match_case`, `ast.mod`,\n`ast.operator`, `ast.pattern`, `ast.slice`, `ast.stmt`, `ast.type_ignore`, `ast.type_param`,\n`ast.unaryop`, and `ast.withitem`.\n"
本 = typing_TypeVar('本', bound=ast.mod, covariant=True)
"`mod` `TypeVar` (Type ***Var***iable) bound to `ast.mod`.\n\n(AI generated docstring)\n\nThe ideograph '本' (běn) means 'module'. Its decimal unicode is 26412. This `covariant` `TypeVar` is\nbound to `ast.mod`, the base class for module-level AST nodes, and its subclasses, `ast.Expression`,\n`ast.FunctionType`, `ast.Interactive`, `ast.Module`, and `ast.Suite`.\n"
口 = typing_TypeVar('口', bound=ast.stmt, covariant=True)
"`stmt` `TypeVar` (Type ***Var***iable) bound to `ast.stmt`.\n\n(AI generated docstring)\n\nThe ideograph '口' (kǒu) means 'statement'. Its decimal unicode is 21475. This `covariant` `TypeVar` is\nbound to `ast.stmt`, the base class for all statement nodes, and its subclasses, `ast.AnnAssign`,\n`ast.Assert`, `ast.Assign`, `ast.AsyncFor`, `ast.AsyncFunctionDef`, `ast.AsyncWith`, `ast.AugAssign`,\n`ast.Break`, `ast.ClassDef`, `ast.Continue`, `ast.Delete`, `ast.Expr`, `ast.For`, `ast.FunctionDef`,\n`ast.Global`, `ast.If`, `ast.Import`, `ast.ImportFrom`, `ast.Match`, `ast.Nonlocal`, `ast.Pass`,\n`ast.Raise`, `ast.Return`, `ast.Try`, `ast.TryStar`, `ast.TypeAlias`, `ast.While`, and `ast.With`.\n"
工位 = typing_TypeVar('工位', bound=ast.expr_context, covariant=True)
"`expr_context` `TypeVar` (Type ***Var***iable) bound to `ast.expr_context`.\n\n(AI generated docstring)\n\nThe ideograph '工位' (gōngwèi) means 'expression context'. Its decimal unicode is 24037 and 20301. This\n`covariant` `TypeVar` is bound to `ast.expr_context`, representing whether an expression appears in\nloading, storing, or deleting context, and its subclasses, `ast.AugLoad`, `ast.AugStore`, `ast.Del`,\n`ast.Load`, `ast.Param`, and `ast.Store`.\n"
工 = typing_TypeVar('工', bound=ast.expr, covariant=True)
"`expr` `TypeVar` (Type ***Var***iable) bound to `ast.expr`.\n\n(AI generated docstring)\n\nThe ideograph '工' (gōng) means 'expression'. Its decimal unicode is 24037. This `covariant` `TypeVar`\nis bound to `ast.expr`, the base class for all expression nodes, and its subclasses, `ast.Attribute`,\n`ast.Await`, `ast.BinOp`, `ast.BoolOp`, `ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`,\n`ast.DictComp`, `ast.FormattedValue`, `ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`,\n`ast.JoinedStr`, `ast.Lambda`, `ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`,\n`ast.SetComp`, `ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`,\n`ast.UnaryOp`, `ast.Yield`, and `ast.YieldFrom`.\n"
一符 = typing_TypeVar('一符', bound=ast.unaryop, covariant=True)
"`unaryop` `TypeVar` (Type ***Var***iable) bound to `ast.unaryop`.\n\n(AI generated docstring)\n\nThe ideograph '一符' (yīfú) means 'unary operator'. Its decimal unicode is 19968 and 31526. This\n`covariant` `TypeVar` is bound to `ast.unaryop`, representing unary operators like negation and\nbitwise NOT, and its subclasses, `ast.Invert`, `ast.Not`, `ast.UAdd`, and `ast.USub`. Together with\n'二符' (binary), '比符' (comparison), and '布尔符' (boolean), these form a semiotic system for operator\ntypes.\n"
二符 = typing_TypeVar('二符', bound=ast.operator, covariant=True)
"`operator` `TypeVar` (Type ***Var***iable) bound to `ast.operator`.\n\n(AI generated docstring)\n\nThe ideograph '二符' (èrfú) means 'binary operator'. Its decimal unicode is 20108 and 31526. This\n`covariant` `TypeVar` is bound to `ast.operator`, representing binary operators like addition and\nmultiplication, and its subclasses, `ast.Add`, `ast.BitAnd`, `ast.BitOr`, `ast.BitXor`, `ast.Div`,\n`ast.FloorDiv`, `ast.LShift`, `ast.MatMult`, `ast.Mod`, `ast.Mult`, `ast.Pow`, `ast.RShift`, and\n`ast.Sub`. Together with '一符' (unary), '比符' (comparison), and '布尔符' (boolean), these form a semiotic\nsystem for operator types.\n"
比符 = typing_TypeVar('比符', bound=ast.cmpop, covariant=True)
"`cmpop` `TypeVar` (Type ***Var***iable) bound to `ast.cmpop`.\n\n(AI generated docstring)\n\nThe ideograph '比符' (bǐfú) means 'comparison operator'. Its decimal unicode is 27604 and 31526. This\n`covariant` `TypeVar` is bound to `ast.cmpop`, representing comparison operators like less than and\nequality, and its subclasses, `ast.Eq`, `ast.Gt`, `ast.GtE`, `ast.In`, `ast.Is`, `ast.IsNot`,\n`ast.Lt`, `ast.LtE`, `ast.NotEq`, and `ast.NotIn`. Together with '一符' (unary), '二符' (binary), and\n'布尔符' (boolean), these form a semiotic system for operator types.\n"
布尔符 = typing_TypeVar('布尔符', bound=ast.boolop, covariant=True)
"`boolop` `TypeVar` (Type ***Var***iable) bound to `ast.boolop`.\n\n(AI generated docstring)\n\nThe ideograph '布尔符' (bùěrfú) means 'boolean operator'. Its decimal unicode is 24067, 23572, and 31526.\nThis `covariant` `TypeVar` is bound to `ast.boolop`, representing boolean operators `and` and `or`,\nand its subclasses, `ast.And` and `ast.Or`. Together with '一符' (unary), '二符' (binary), and '比符'\n(comparison), these form a semiotic system for operator types.\n"
常 = typing_TypeVar('常', bound=ast.Constant, covariant=True)
"`Constant` `TypeVar` (Type ***Var***iable) bound to `ast.Constant`.\n\n(AI generated docstring)\n\nThe ideograph '常' (cháng) means 'constant'. Its decimal unicode is 24120. This `covariant` `TypeVar`\nis bound to `ast.Constant`, representing literal constant values in Python code, and its subclasses, .\n"
拦 = typing_TypeVar('拦', bound=ast.excepthandler, covariant=True)
"`excepthandler` `TypeVar` (Type ***Var***iable) bound to `ast.excepthandler`.\n\n(AI generated docstring)\n\nThe ideograph '拦' (lán) means 'exception handler'. Its decimal unicode is 25318. This `covariant`\n`TypeVar` is bound to `ast.excepthandler`, representing `except` clauses in try statements, and its\nsubclasses, `ast.ExceptHandler`.\n"
俪 = typing_TypeVar('俪', bound=ast.pattern, covariant=True)
"`pattern` `TypeVar` (Type ***Var***iable) bound to `ast.pattern`.\n\n(AI generated docstring)\n\nThe ideograph '俪' (lì) means 'pattern'. Its decimal unicode is 20458. This `covariant` `TypeVar` is\nbound to `ast.pattern`, representing patterns used in structural pattern matching, and its subclasses,\n`ast.MatchAs`, `ast.MatchClass`, `ast.MatchMapping`, `ast.MatchOr`, `ast.MatchSequence`,\n`ast.MatchSingleton`, `ast.MatchStar`, and `ast.MatchValue`.\n"
忽 = typing_TypeVar('忽', bound=ast.type_ignore, covariant=True)
"`type_ignore` `TypeVar` (Type ***Var***iable) bound to `ast.type_ignore`.\n\n(AI generated docstring)\n\nThe ideograph '忽' (hū) means 'ignore'. Its decimal unicode is 24573. This `covariant` `TypeVar` is\nbound to `ast.type_ignore`, representing type checker ignore comments, and its subclasses,\n`ast.TypeIgnore`.\n"
形 = typing_TypeVar('形', bound=ast.type_param, covariant=True)
"`type_param` `TypeVar` (Type ***Var***iable) bound to `ast.type_param`.\n\n(AI generated docstring)\n\nThe ideograph '形' (xíng) means 'type parameter'. Its decimal unicode is 24418. This `covariant`\n`TypeVar` is bound to `ast.type_param`, representing type parameters in generic classes and functions,\nand its subclasses, `ast.ParamSpec`, `ast.TypeVar`, and `ast.TypeVarTuple`.\n"

class ast_attributes[形intOrNone: (int, int | None) = int | None](TypedDict, total=False, closed=True):
	"""Optional source positions for an `ast.AST` node.

	(AI generated docstring)

	You can annotate `**keywordArguments` of a `Make` method with `Unpack[ast_attributes]` so that the
	method accepts the source positions of the node that it makes. Every key is optional. `lineno` and
	`end_lineno` are 1-based line numbers, and `col_offset` and `end_col_offset` are 0-based UTF-8
	byte offsets. Most `ast.expr` and `ast.stmt` subclasses, `ast.alias`, `ast.excepthandler`, and
	`ast.keyword` use `ast_attributes`.

	The type parameter `形intOrNone` is the type of `end_lineno` and `end_col_offset`, and its default
	is `int | None`, so `end_lineno` and `end_col_offset` may be `None`. `ast.pattern`,
	`ast.type_param`, their subclasses, and `ast.TypeAlias` use `ast_attributes[int]`, so their
	`end_lineno` and `end_col_offset` cannot be `None`.
	"""

	lineno: int
	col_offset: int
	end_lineno: 形intOrNone
	end_col_offset: 形intOrNone

class ast_attributes_type_comment[形intOrNone: (int, int | None) = int | None](TypedDict, total=False, closed=True):
	"""Optional source positions and `type_comment` for an `ast.AST` node that accepts a type comment.

	(AI generated docstring)

	You can annotate `**keywordArguments` of a `Make` method with
	`Unpack[ast_attributes_type_comment]` so that the method accepts the source positions and the type
	comment of the node that it makes. Every key is optional. `lineno`, `col_offset`, `end_lineno`,
	`end_col_offset`, and the type parameter `形intOrNone` have the same meaning as in
	`ast_attributes`. `type_comment` is the text after `# type:` in a type comment, or `None`.
	`ast.arg`, `ast.Assign`, `ast.AsyncFor`, `ast.AsyncFunctionDef`, `ast.AsyncWith`, `ast.For`,
	`ast.FunctionDef`, and `ast.With` use `ast_attributes_type_comment`.
	"""

	lineno: int
	col_offset: int
	end_lineno: 形intOrNone
	end_col_offset: 形intOrNone
	type_comment: str | None

type hasDOTannotation = hasDOTannotation_expr | hasDOTannotation_exprOrNone
type hasDOTannotation_expr = ast.AnnAssign
type hasDOTannotation_exprOrNone = ast.arg
type hasDOTarg = hasDOTarg_str | hasDOTarg_strOrNone
type hasDOTarg_str = ast.arg
type hasDOTarg_strOrNone = ast.keyword
type hasDOTargs = hasDOTargs_arguments | hasDOTargs_list_arg | hasDOTargs_list_expr
type hasDOTargs_arguments = ast.AsyncFunctionDef | ast.FunctionDef | ast.Lambda
type hasDOTargs_list_arg = ast.arguments
type hasDOTargs_list_expr = ast.Call
type hasDOTargtypes = ast.FunctionType
type hasDOTasname = ast.alias
type hasDOTattr = ast.Attribute
type hasDOTbases = ast.ClassDef
type hasDOTbody = hasDOTbody_expr | hasDOTbody_list_stmt
type hasDOTbody_expr = ast.Expression | ast.IfExp | ast.Lambda
type hasDOTbody_list_stmt = (
	ast.AsyncFor
	| ast.AsyncFunctionDef
	| ast.AsyncWith
	| ast.ClassDef
	| ast.ExceptHandler
	| ast.For
	| ast.FunctionDef
	| ast.If
	| ast.Interactive
	| ast.match_case
	| ast.Module
	| ast.Try
	| ast.TryStar
	| ast.While
	| ast.With
)
type hasDOTbound = ast.TypeVar
type hasDOTcases = ast.Match
type hasDOTcause = ast.Raise
type hasDOTcls = ast.MatchClass
type hasDOTcomparators = ast.Compare
type hasDOTcontext_expr = ast.withitem
type hasDOTconversion = ast.FormattedValue | ast.Interpolation
type hasDOTctx = ast.Attribute | ast.List | ast.Name | ast.Starred | ast.Subscript | ast.Tuple
type hasDOTdecorator_list = ast.AsyncFunctionDef | ast.ClassDef | ast.FunctionDef
type hasDOTdefault_value = ast.ParamSpec | ast.TypeVar | ast.TypeVarTuple
type hasDOTdefaults = ast.arguments
type hasDOTelt = ast.GeneratorExp | ast.ListComp | ast.SetComp
type hasDOTelts = ast.List | ast.Set | ast.Tuple
type hasDOTexc = ast.Raise
type hasDOTfinalbody = ast.Try | ast.TryStar
type hasDOTformat_spec = ast.FormattedValue | ast.Interpolation
type hasDOTfunc = ast.Call
type hasDOTgenerators = ast.DictComp | ast.GeneratorExp | ast.ListComp | ast.SetComp
type hasDOTguard = ast.match_case
type hasDOThandlers = ast.Try | ast.TryStar
type hasDOTid = ast.Name
type hasDOTifs = ast.comprehension
type hasDOTis_async = ast.comprehension
if sys.version_info >= (3, 15):
	type hasDOTis_lazy = ast.Import | ast.ImportFrom
type hasDOTitems = ast.AsyncWith | ast.With
type hasDOTiter = ast.AsyncFor | ast.comprehension | ast.For
type hasDOTkey = ast.DictComp
type hasDOTkeys = hasDOTkeys_list_expr | hasDOTkeys_list_exprOrNone
type hasDOTkeys_list_expr = ast.MatchMapping
type hasDOTkeys_list_exprOrNone = ast.Dict
type hasDOTkeywords = ast.Call | ast.ClassDef
type hasDOTkind = ast.Constant
type hasDOTkw_defaults = ast.arguments
type hasDOTkwarg = ast.arguments
type hasDOTkwd_attrs = ast.MatchClass
type hasDOTkwd_patterns = ast.MatchClass
type hasDOTkwonlyargs = ast.arguments
type hasDOTleft = ast.BinOp | ast.Compare
type hasDOTlevel = ast.ImportFrom
type hasDOTlineno = ast.TypeIgnore
type hasDOTlower = ast.Slice
type hasDOTmodule = ast.ImportFrom
type hasDOTmsg = ast.Assert
type hasDOTname = hasDOTname_Name | hasDOTname_str | hasDOTname_strOrNone
type hasDOTname_Name = ast.TypeAlias
type hasDOTname_str = ast.alias | ast.AsyncFunctionDef | ast.ClassDef | ast.FunctionDef | ast.ParamSpec | ast.TypeVar | ast.TypeVarTuple
type hasDOTname_strOrNone = ast.ExceptHandler | ast.MatchAs | ast.MatchStar
type hasDOTnames = hasDOTnames_list_alias | hasDOTnames_list_str
type hasDOTnames_list_alias = ast.Import | ast.ImportFrom
type hasDOTnames_list_str = ast.Global | ast.Nonlocal
type hasDOTop = hasDOTop_boolop | hasDOTop_operator | hasDOTop_unaryop
type hasDOTop_boolop = ast.BoolOp
type hasDOTop_operator = ast.AugAssign | ast.BinOp
type hasDOTop_unaryop = ast.UnaryOp
type hasDOToperand = ast.UnaryOp
type hasDOTops = ast.Compare
type hasDOToptional_vars = ast.withitem
type hasDOTorelse = hasDOTorelse_expr | hasDOTorelse_list_stmt
type hasDOTorelse_expr = ast.IfExp
type hasDOTorelse_list_stmt = ast.AsyncFor | ast.For | ast.If | ast.Try | ast.TryStar | ast.While
type hasDOTpattern = hasDOTpattern_pattern | hasDOTpattern_patternOrNone
type hasDOTpattern_pattern = ast.match_case
type hasDOTpattern_patternOrNone = ast.MatchAs
type hasDOTpatterns = ast.MatchClass | ast.MatchMapping | ast.MatchOr | ast.MatchSequence
type hasDOTposonlyargs = ast.arguments
type hasDOTrest = ast.MatchMapping
type hasDOTreturns = hasDOTreturns_expr | hasDOTreturns_exprOrNone
type hasDOTreturns_expr = ast.FunctionType
type hasDOTreturns_exprOrNone = ast.AsyncFunctionDef | ast.FunctionDef
type hasDOTright = ast.BinOp
type hasDOTsimple = ast.AnnAssign
type hasDOTslice = ast.Subscript
type hasDOTstep = ast.Slice
type hasDOTstr = ast.Interpolation
type hasDOTsubject = ast.Match
type hasDOTtag = ast.TypeIgnore
type hasDOTtarget = hasDOTtarget_expr | hasDOTtarget_Name | hasDOTtarget_NameOrAttributeOrSubscript
type hasDOTtarget_Name = ast.NamedExpr
type hasDOTtarget_NameOrAttributeOrSubscript = ast.AnnAssign | ast.AugAssign
type hasDOTtarget_expr = ast.AsyncFor | ast.comprehension | ast.For
type hasDOTtargets = ast.Assign | ast.Delete
type hasDOTtest = ast.Assert | ast.If | ast.IfExp | ast.While
type hasDOTtype = ast.ExceptHandler
type hasDOTtype_comment = ast.arg | ast.Assign | ast.AsyncFor | ast.AsyncFunctionDef | ast.AsyncWith | ast.For | ast.FunctionDef | ast.With
type hasDOTtype_ignores = ast.Module
type hasDOTtype_params = ast.AsyncFunctionDef | ast.ClassDef | ast.FunctionDef | ast.TypeAlias
type hasDOTupper = ast.Slice
type hasDOTvalue = hasDOTvalue_ast_ConstantValue | hasDOTvalue_boolOrNone | hasDOTvalue_expr | hasDOTvalue_exprOrNone
type hasDOTvalue_ast_ConstantValue = ast.Constant
type hasDOTvalue_boolOrNone = ast.MatchSingleton
type hasDOTvalue_expr = (
	ast.Assign
	| ast.Attribute
	| ast.AugAssign
	| ast.Await
	| ast.DictComp
	| ast.Expr
	| ast.FormattedValue
	| ast.Interpolation
	| ast.keyword
	| ast.MatchValue
	| ast.NamedExpr
	| ast.Starred
	| ast.Subscript
	| ast.TypeAlias
	| ast.YieldFrom
)
type hasDOTvalue_exprOrNone = ast.AnnAssign | ast.Return | ast.Yield
type hasDOTvalues = ast.BoolOp | ast.Dict | ast.JoinedStr | ast.TemplateStr
type hasDOTvararg = ast.arguments
