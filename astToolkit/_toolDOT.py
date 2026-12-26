"""Automatically generated file, so changes may be overwritten."""

from __future__ import annotations

from typing import overload, TYPE_CHECKING
import sys

if TYPE_CHECKING:
	from astToolkit.theTypes import (
		ast_ConstantValue, hasDOTannotation, hasDOTannotation_expr, hasDOTannotation_exprOrNone, hasDOTarg, hasDOTarg_str, hasDOTarg_strOrNone,
		hasDOTargs, hasDOTargs_arguments, hasDOTargs_list_arg, hasDOTargs_list_expr, hasDOTargtypes, hasDOTasname, hasDOTattr, hasDOTbases,
		hasDOTbody, hasDOTbody_expr, hasDOTbody_list_stmt, hasDOTbound, hasDOTcases, hasDOTcause, hasDOTcls, hasDOTcomparators,
		hasDOTcontext_expr, hasDOTconversion, hasDOTctx, hasDOTdecorator_list, hasDOTdefault_value, hasDOTdefaults, hasDOTelt, hasDOTelts,
		hasDOTexc, hasDOTfinalbody, hasDOTformat_spec, hasDOTfunc, hasDOTgenerators, hasDOTguard, hasDOThandlers, hasDOTid, hasDOTifs,
		hasDOTis_async, hasDOTitems, hasDOTiter, hasDOTkey, hasDOTkeys, hasDOTkeys_list_expr, hasDOTkeys_list_exprOrNone, hasDOTkeywords,
		hasDOTkind, hasDOTkw_defaults, hasDOTkwarg, hasDOTkwd_attrs, hasDOTkwd_patterns, hasDOTkwonlyargs, hasDOTleft, hasDOTlevel, hasDOTlineno,
		hasDOTlower, hasDOTmodule, hasDOTmsg, hasDOTname, hasDOTname_Name, hasDOTname_str, hasDOTname_strOrNone, hasDOTnames,
		hasDOTnames_list_alias, hasDOTnames_list_str, hasDOTop, hasDOTop_boolop, hasDOTop_operator, hasDOTop_unaryop, hasDOToperand, hasDOTops,
		hasDOToptional_vars, hasDOTorelse, hasDOTorelse_expr, hasDOTorelse_list_stmt, hasDOTpattern, hasDOTpattern_pattern,
		hasDOTpattern_patternOrNone, hasDOTpatterns, hasDOTposonlyargs, hasDOTrest, hasDOTreturns, hasDOTreturns_expr, hasDOTreturns_exprOrNone,
		hasDOTright, hasDOTsimple, hasDOTslice, hasDOTstep, hasDOTstr, hasDOTsubject, hasDOTtag, hasDOTtarget, hasDOTtarget_expr,
		hasDOTtarget_Name, hasDOTtarget_NameOrAttributeOrSubscript, hasDOTtargets, hasDOTtest, hasDOTtype, hasDOTtype_comment, hasDOTtype_ignores,
		hasDOTtype_params, hasDOTupper, hasDOTvalue, hasDOTvalue_ast_ConstantValue, hasDOTvalue_boolOrNone, hasDOTvalue_expr,
		hasDOTvalue_exprOrNone, hasDOTvalues, hasDOTvararg)
	from collections.abc import Sequence
	import ast
	import builtins

	if sys.version_info >= (3, 15):
		from astToolkit.theTypes import hasDOTis_lazy

class DOT:
	"""Access attributes and sub-nodes of AST elements via consistent accessor methods.

	The `DOT` class provides static methods to access specific attributes of different types of AST
	nodes in a consistent way. This simplifies attribute access across various node types and improves
	code readability by abstracting the underlying AST structure details.

	`DOT` is designed for safe, read-only access to node properties, unlike the `Grab` class, which is
	designed for modifying node attributes.
	"""

	@staticmethod
	@overload
	def annotation(node: hasDOTannotation_expr) -> ast.expr:
		"""Read the `annotation` field of an AST `class`.

		For `ast.AnnAssign`, the method returns `ast.expr`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	@overload
	def annotation(node: hasDOTannotation_exprOrNone) -> ast.expr | None:
		"""Read the `annotation` field of an AST `class`.

		For `ast.arg`, the method returns `ast.expr | None`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	def annotation(node: hasDOTannotation) -> ast.expr | None:
		"""Read the `annotation` field of an AST `class`.

		For `ast.AnnAssign`, the method returns `ast.expr`.

		For `ast.arg`, the method returns `ast.expr | None`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""
		return node.annotation

	@staticmethod
	@overload
	def arg(node: hasDOTarg_str) -> builtins.str:
		"""Read the `arg` field of an AST `class`.

		For `ast.arg`, the method returns `builtins.str`.
		"""

	@staticmethod
	@overload
	def arg(node: hasDOTarg_strOrNone) -> builtins.str | None:
		"""Read the `arg` field of an AST `class`.

		For `ast.keyword`, the method returns `builtins.str | None`.
		"""

	@staticmethod
	def arg(node: hasDOTarg) -> builtins.str | None:
		"""Read the `arg` field of an AST `class`.

		For `ast.arg`, the method returns `builtins.str`.

		For `ast.keyword`, the method returns `builtins.str | None`.
		"""
		return node.arg

	@staticmethod
	@overload
	def args(node: hasDOTargs_arguments) -> ast.arguments:
		"""Read the `args` field of an AST `class`.

		For `ast.AsyncFunctionDef`, `ast.FunctionDef`, and `ast.Lambda`, the method returns
		`ast.arguments`.
		"""

	@staticmethod
	@overload
	def args(node: hasDOTargs_list_arg) -> list[ast.arg]:
		"""Read the `args` field of an AST `class`.

		For `ast.arguments`, the method returns `list[ast.arg]`.
		"""

	@staticmethod
	@overload
	def args(node: hasDOTargs_list_expr) -> Sequence[ast.expr]:
		"""Read the `args` field of an AST `class`.

		For `ast.Call`, the method returns `Sequence[ast.expr]`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	def args(node: hasDOTargs) -> ast.arguments | list[ast.arg] | Sequence[ast.expr]:
		"""Read the `args` field of an AST `class`.

		For `ast.AsyncFunctionDef`, `ast.FunctionDef`, and `ast.Lambda`, the method returns
		`ast.arguments`.

		For `ast.arguments`, the method returns `list[ast.arg]`.

		For `ast.Call`, the method returns `Sequence[ast.expr]`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""
		return node.args

	@staticmethod
	def argtypes(node: hasDOTargtypes) -> Sequence[ast.expr]:
		"""Read the `argtypes` field of an AST `class`.

		For `ast.FunctionType`, the method returns `Sequence[ast.expr]`.
		"""
		return node.argtypes

	@staticmethod
	def asname(node: hasDOTasname) -> builtins.str | None:
		"""Read the `asname` field of an AST `class`.

		For `ast.alias`, the method returns `builtins.str | None`.
		"""
		return node.asname

	@staticmethod
	def attr(node: hasDOTattr) -> builtins.str:
		"""Read the `attr` field of an AST `class`.

		For `ast.Attribute`, the method returns `builtins.str`.
		"""
		return node.attr

	@staticmethod
	def bases(node: hasDOTbases) -> Sequence[ast.expr]:
		"""Read the `bases` field of an AST `class`.

		For `ast.ClassDef`, the method returns `Sequence[ast.expr]`.
		"""
		return node.bases

	@staticmethod
	@overload
	def body(node: hasDOTbody_expr) -> ast.expr:
		"""Read the `body` field of an AST `class`.

		For `ast.Expression`, `ast.IfExp`, and `ast.Lambda`, the method returns `ast.expr`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	@overload
	def body(node: hasDOTbody_list_stmt) -> Sequence[ast.stmt]:
		"""Read the `body` field of an AST `class`.

		For `ast.AsyncFor`, `ast.AsyncFunctionDef`, `ast.AsyncWith`, `ast.ClassDef`,
		`ast.ExceptHandler`, `ast.For`, `ast.FunctionDef`, `ast.If`, `ast.Interactive`,
		`ast.match_case`, `ast.Module`, `ast.Try`, `ast.TryStar`, `ast.While`, and `ast.With`, the
		method returns `Sequence[ast.stmt]`.

		The subclasses of `ast.stmt` are `ast.AnnAssign`, `ast.Assert`, `ast.Assign`, `ast.AsyncFor`,
		`ast.AsyncFunctionDef`, `ast.AsyncWith`, `ast.AugAssign`, `ast.Break`, `ast.ClassDef`,
		`ast.Continue`, `ast.Delete`, `ast.Expr`, `ast.For`, `ast.FunctionDef`, `ast.Global`,
		`ast.If`, `ast.Import`, `ast.ImportFrom`, `ast.Match`, `ast.Nonlocal`, `ast.Pass`,
		`ast.Raise`, `ast.Return`, `ast.Try`, `ast.TryStar`, `ast.TypeAlias`, `ast.While`, and
		`ast.With`.
		"""

	@staticmethod
	def body(node: hasDOTbody) -> ast.expr | Sequence[ast.stmt]:
		"""Read the `body` field of an AST `class`.

		For `ast.Expression`, `ast.IfExp`, and `ast.Lambda`, the method returns `ast.expr`.

		For `ast.AsyncFor`, `ast.AsyncFunctionDef`, `ast.AsyncWith`, `ast.ClassDef`,
		`ast.ExceptHandler`, `ast.For`, `ast.FunctionDef`, `ast.If`, `ast.Interactive`,
		`ast.match_case`, `ast.Module`, `ast.Try`, `ast.TryStar`, `ast.While`, and `ast.With`, the
		method returns `Sequence[ast.stmt]`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.

		The subclasses of `ast.stmt` are `ast.AnnAssign`, `ast.Assert`, `ast.Assign`, `ast.AsyncFor`,
		`ast.AsyncFunctionDef`, `ast.AsyncWith`, `ast.AugAssign`, `ast.Break`, `ast.ClassDef`,
		`ast.Continue`, `ast.Delete`, `ast.Expr`, `ast.For`, `ast.FunctionDef`, `ast.Global`,
		`ast.If`, `ast.Import`, `ast.ImportFrom`, `ast.Match`, `ast.Nonlocal`, `ast.Pass`,
		`ast.Raise`, `ast.Return`, `ast.Try`, `ast.TryStar`, `ast.TypeAlias`, `ast.While`, and
		`ast.With`.
		"""
		return node.body

	@staticmethod
	def bound(node: hasDOTbound) -> ast.expr | None:
		"""Read the `bound` field of an AST `class`.

		For `ast.TypeVar`, the method returns `ast.expr | None`.
		"""
		return node.bound

	@staticmethod
	def cases(node: hasDOTcases) -> list[ast.match_case]:
		"""Read the `cases` field of an AST `class`.

		For `ast.Match`, the method returns `list[ast.match_case]`.
		"""
		return node.cases

	@staticmethod
	def cause(node: hasDOTcause) -> ast.expr | None:
		"""Read the `cause` field of an AST `class`.

		For `ast.Raise`, the method returns `ast.expr | None`.
		"""
		return node.cause

	@staticmethod
	def cls(node: hasDOTcls) -> ast.expr:
		"""Read the `cls` field of an AST `class`.

		For `ast.MatchClass`, the method returns `ast.expr`.
		"""
		return node.cls

	@staticmethod
	def comparators(node: hasDOTcomparators) -> Sequence[ast.expr]:
		"""Read the `comparators` field of an AST `class`.

		For `ast.Compare`, the method returns `Sequence[ast.expr]`.
		"""
		return node.comparators

	@staticmethod
	def context_expr(node: hasDOTcontext_expr) -> ast.expr:
		"""Read the `context_expr` field of an AST `class`.

		For `ast.withitem`, the method returns `ast.expr`.
		"""
		return node.context_expr

	@staticmethod
	def conversion(node: hasDOTconversion) -> int:
		"""Read the `conversion` field of an AST `class`.

		For `ast.FormattedValue` and `ast.Interpolation`, the method returns `int`.
		"""
		return node.conversion

	@staticmethod
	def ctx(node: hasDOTctx) -> ast.expr_context:
		"""Read the `ctx` field of an AST `class`.

		For `ast.Attribute`, `ast.List`, `ast.Name`, `ast.Starred`, `ast.Subscript`, and `ast.Tuple`,
		the method returns `ast.expr_context`.
		"""
		return node.ctx

	@staticmethod
	def decorator_list(node: hasDOTdecorator_list) -> Sequence[ast.expr]:
		"""Read the `decorator_list` field of an AST `class`.

		For `ast.AsyncFunctionDef`, `ast.ClassDef`, and `ast.FunctionDef`, the method returns
		`Sequence[ast.expr]`.
		"""
		return node.decorator_list

	@staticmethod
	def default_value(node: hasDOTdefault_value) -> ast.expr | None:
		"""Read the `default_value` field of an AST `class`.

		For `ast.ParamSpec`, `ast.TypeVar`, and `ast.TypeVarTuple`, the method returns
		`ast.expr | None`.
		"""
		return node.default_value

	@staticmethod
	def defaults(node: hasDOTdefaults) -> Sequence[ast.expr]:
		"""Read the `defaults` field of an AST `class`.

		For `ast.arguments`, the method returns `Sequence[ast.expr]`.
		"""
		return node.defaults

	@staticmethod
	def elt(node: hasDOTelt) -> ast.expr:
		"""Read the `elt` field of an AST `class`.

		For `ast.GeneratorExp`, `ast.ListComp`, and `ast.SetComp`, the method returns `ast.expr`.
		"""
		return node.elt

	@staticmethod
	def elts(node: hasDOTelts) -> Sequence[ast.expr]:
		"""Read the `elts` field of an AST `class`.

		For `ast.List`, `ast.Set`, and `ast.Tuple`, the method returns `Sequence[ast.expr]`.
		"""
		return node.elts

	@staticmethod
	def exc(node: hasDOTexc) -> ast.expr | None:
		"""Read the `exc` field of an AST `class`.

		For `ast.Raise`, the method returns `ast.expr | None`.
		"""
		return node.exc

	@staticmethod
	def finalbody(node: hasDOTfinalbody) -> Sequence[ast.stmt]:
		"""Read the `finalbody` field of an AST `class`.

		For `ast.Try` and `ast.TryStar`, the method returns `Sequence[ast.stmt]`.
		"""
		return node.finalbody

	@staticmethod
	def format_spec(node: hasDOTformat_spec) -> ast.expr | None:
		"""Read the `format_spec` field of an AST `class`.

		For `ast.FormattedValue` and `ast.Interpolation`, the method returns `ast.expr | None`.
		"""
		return node.format_spec

	@staticmethod
	def func(node: hasDOTfunc) -> ast.expr:
		"""Read the `func` field of an AST `class`.

		For `ast.Call`, the method returns `ast.expr`.
		"""
		return node.func

	@staticmethod
	def generators(node: hasDOTgenerators) -> list[ast.comprehension]:
		"""Read the `generators` field of an AST `class`.

		For `ast.DictComp`, `ast.GeneratorExp`, `ast.ListComp`, and `ast.SetComp`, the method returns
		`list[ast.comprehension]`.
		"""
		return node.generators

	@staticmethod
	def guard(node: hasDOTguard) -> ast.expr | None:
		"""Read the `guard` field of an AST `class`.

		For `ast.match_case`, the method returns `ast.expr | None`.
		"""
		return node.guard

	@staticmethod
	def handlers(node: hasDOThandlers) -> list[ast.ExceptHandler]:
		"""Read the `handlers` field of an AST `class`.

		For `ast.Try` and `ast.TryStar`, the method returns `list[ast.ExceptHandler]`.
		"""
		return node.handlers

	@staticmethod
	def id(node: hasDOTid) -> builtins.str:
		"""Read the `id` field of an AST `class`.

		For `ast.Name`, the method returns `builtins.str`.
		"""
		return node.id

	@staticmethod
	def ifs(node: hasDOTifs) -> Sequence[ast.expr]:
		"""Read the `ifs` field of an AST `class`.

		For `ast.comprehension`, the method returns `Sequence[ast.expr]`.
		"""
		return node.ifs

	@staticmethod
	def is_async(node: hasDOTis_async) -> int:
		"""Read the `is_async` field of an AST `class`.

		For `ast.comprehension`, the method returns `int`.
		"""
		return node.is_async

	if sys.version_info >= (3, 15):

		@staticmethod
		def is_lazy(node: hasDOTis_lazy) -> bool | None:
			"""Read the `is_lazy` field of an AST `class`.

			For `ast.Import` and `ast.ImportFrom`, the method returns `bool | None`.
			"""
			return node.is_lazy

	@staticmethod
	def items(node: hasDOTitems) -> list[ast.withitem]:
		"""Read the `items` field of an AST `class`.

		For `ast.AsyncWith` and `ast.With`, the method returns `list[ast.withitem]`.
		"""
		return node.items

	@staticmethod
	def iter(node: hasDOTiter) -> ast.expr:
		"""Read the `iter` field of an AST `class`.

		For `ast.AsyncFor`, `ast.comprehension`, and `ast.For`, the method returns `ast.expr`.
		"""
		return node.iter

	@staticmethod
	def key(node: hasDOTkey) -> ast.expr:
		"""Read the `key` field of an AST `class`.

		For `ast.DictComp`, the method returns `ast.expr`.
		"""
		return node.key

	@staticmethod
	@overload
	def keys(node: hasDOTkeys_list_expr) -> Sequence[ast.expr]:
		"""Read the `keys` field of an AST `class`.

		For `ast.MatchMapping`, the method returns `Sequence[ast.expr]`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	@overload
	def keys(node: hasDOTkeys_list_exprOrNone) -> Sequence[ast.expr | None]:
		"""Read the `keys` field of an AST `class`.

		For `ast.Dict`, the method returns `Sequence[ast.expr | None]`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	def keys(node: hasDOTkeys) -> Sequence[ast.expr | None] | Sequence[ast.expr]:
		"""Read the `keys` field of an AST `class`.

		For `ast.MatchMapping`, the method returns `Sequence[ast.expr]`.

		For `ast.Dict`, the method returns `Sequence[ast.expr | None]`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""
		return node.keys

	@staticmethod
	def keywords(node: hasDOTkeywords) -> list[ast.keyword]:
		"""Read the `keywords` field of an AST `class`.

		For `ast.Call` and `ast.ClassDef`, the method returns `list[ast.keyword]`.
		"""
		return node.keywords

	@staticmethod
	def kind(node: hasDOTkind) -> builtins.str | None:
		"""Read the `kind` field of an AST `class`.

		For `ast.Constant`, the method returns `builtins.str | None`.
		"""
		return node.kind

	@staticmethod
	def kw_defaults(node: hasDOTkw_defaults) -> Sequence[ast.expr | None]:
		"""Read the `kw_defaults` field of an AST `class`.

		For `ast.arguments`, the method returns `Sequence[ast.expr | None]`.
		"""
		return node.kw_defaults

	@staticmethod
	def kwarg(node: hasDOTkwarg) -> ast.arg | None:
		"""Read the `kwarg` field of an AST `class`.

		For `ast.arguments`, the method returns `ast.arg | None`.
		"""
		return node.kwarg

	@staticmethod
	def kwd_attrs(node: hasDOTkwd_attrs) -> list[builtins.str]:
		"""Read the `kwd_attrs` field of an AST `class`.

		For `ast.MatchClass`, the method returns `list[builtins.str]`.
		"""
		return node.kwd_attrs

	@staticmethod
	def kwd_patterns(node: hasDOTkwd_patterns) -> Sequence[ast.pattern]:
		"""Read the `kwd_patterns` field of an AST `class`.

		For `ast.MatchClass`, the method returns `Sequence[ast.pattern]`.
		"""
		return node.kwd_patterns

	@staticmethod
	def kwonlyargs(node: hasDOTkwonlyargs) -> list[ast.arg]:
		"""Read the `kwonlyargs` field of an AST `class`.

		For `ast.arguments`, the method returns `list[ast.arg]`.
		"""
		return node.kwonlyargs

	@staticmethod
	def left(node: hasDOTleft) -> ast.expr:
		"""Read the `left` field of an AST `class`.

		For `ast.BinOp` and `ast.Compare`, the method returns `ast.expr`.
		"""
		return node.left

	@staticmethod
	def level(node: hasDOTlevel) -> int:
		"""Read the `level` field of an AST `class`.

		For `ast.ImportFrom`, the method returns `int`.
		"""
		return node.level

	@staticmethod
	def lineno(node: hasDOTlineno) -> int:
		"""Read the `lineno` field of an AST `class`.

		For `ast.TypeIgnore`, the method returns `int`.
		"""
		return node.lineno

	@staticmethod
	def lower(node: hasDOTlower) -> ast.expr | None:
		"""Read the `lower` field of an AST `class`.

		For `ast.Slice`, the method returns `ast.expr | None`.
		"""
		return node.lower

	@staticmethod
	def module(node: hasDOTmodule) -> builtins.str | None:
		"""Read the `module` field of an AST `class`.

		For `ast.ImportFrom`, the method returns `builtins.str | None`.
		"""
		return node.module

	@staticmethod
	def msg(node: hasDOTmsg) -> ast.expr | None:
		"""Read the `msg` field of an AST `class`.

		For `ast.Assert`, the method returns `ast.expr | None`.
		"""
		return node.msg

	@staticmethod
	@overload
	def name(node: hasDOTname_Name) -> ast.Name:
		"""Read the `name` field of an AST `class`.

		For `ast.TypeAlias`, the method returns `ast.Name`.
		"""

	@staticmethod
	@overload
	def name(node: hasDOTname_str) -> builtins.str:
		"""Read the `name` field of an AST `class`.

		For `ast.alias`, `ast.AsyncFunctionDef`, `ast.ClassDef`, `ast.FunctionDef`, `ast.ParamSpec`,
		`ast.TypeVar`, and `ast.TypeVarTuple`, the method returns `builtins.str`.
		"""

	@staticmethod
	@overload
	def name(node: hasDOTname_strOrNone) -> builtins.str | None:
		"""Read the `name` field of an AST `class`.

		For `ast.ExceptHandler`, `ast.MatchAs`, and `ast.MatchStar`, the method returns
		`builtins.str | None`.
		"""

	@staticmethod
	def name(node: hasDOTname) -> ast.Name | builtins.str | None:
		"""Read the `name` field of an AST `class`.

		For `ast.TypeAlias`, the method returns `ast.Name`.

		For `ast.alias`, `ast.AsyncFunctionDef`, `ast.ClassDef`, `ast.FunctionDef`, `ast.ParamSpec`,
		`ast.TypeVar`, and `ast.TypeVarTuple`, the method returns `builtins.str`.

		For `ast.ExceptHandler`, `ast.MatchAs`, and `ast.MatchStar`, the method returns
		`builtins.str | None`.
		"""
		return node.name

	@staticmethod
	@overload
	def names(node: hasDOTnames_list_alias) -> list[ast.alias]:
		"""Read the `names` field of an AST `class`.

		For `ast.Import` and `ast.ImportFrom`, the method returns `list[ast.alias]`.
		"""

	@staticmethod
	@overload
	def names(node: hasDOTnames_list_str) -> list[builtins.str]:
		"""Read the `names` field of an AST `class`.

		For `ast.Global` and `ast.Nonlocal`, the method returns `list[builtins.str]`.
		"""

	@staticmethod
	def names(node: hasDOTnames) -> list[ast.alias] | list[builtins.str]:
		"""Read the `names` field of an AST `class`.

		For `ast.Import` and `ast.ImportFrom`, the method returns `list[ast.alias]`.

		For `ast.Global` and `ast.Nonlocal`, the method returns `list[builtins.str]`.
		"""
		return node.names

	@staticmethod
	@overload
	def op(node: hasDOTop_boolop) -> ast.boolop:
		"""Read the `op` field of an AST `class`.

		For `ast.BoolOp`, the method returns `ast.boolop`.

		The subclasses of `ast.boolop` are `ast.And` and `ast.Or`.
		"""

	@staticmethod
	@overload
	def op(node: hasDOTop_operator) -> ast.operator:
		"""Read the `op` field of an AST `class`.

		For `ast.AugAssign` and `ast.BinOp`, the method returns `ast.operator`.

		The subclasses of `ast.operator` are `ast.Add`, `ast.BitAnd`, `ast.BitOr`, `ast.BitXor`,
		`ast.Div`, `ast.FloorDiv`, `ast.LShift`, `ast.MatMult`, `ast.Mod`, `ast.Mult`, `ast.Pow`,
		`ast.RShift`, and `ast.Sub`.
		"""

	@staticmethod
	@overload
	def op(node: hasDOTop_unaryop) -> ast.unaryop:
		"""Read the `op` field of an AST `class`.

		For `ast.UnaryOp`, the method returns `ast.unaryop`.

		The subclasses of `ast.unaryop` are `ast.Invert`, `ast.Not`, `ast.UAdd`, and `ast.USub`.
		"""

	@staticmethod
	def op(node: hasDOTop) -> ast.boolop | ast.operator | ast.unaryop:
		"""Read the `op` field of an AST `class`.

		For `ast.BoolOp`, the method returns `ast.boolop`.

		For `ast.AugAssign` and `ast.BinOp`, the method returns `ast.operator`.

		For `ast.UnaryOp`, the method returns `ast.unaryop`.

		The subclasses of `ast.boolop` are `ast.And` and `ast.Or`.

		The subclasses of `ast.operator` are `ast.Add`, `ast.BitAnd`, `ast.BitOr`, `ast.BitXor`,
		`ast.Div`, `ast.FloorDiv`, `ast.LShift`, `ast.MatMult`, `ast.Mod`, `ast.Mult`, `ast.Pow`,
		`ast.RShift`, and `ast.Sub`.

		The subclasses of `ast.unaryop` are `ast.Invert`, `ast.Not`, `ast.UAdd`, and `ast.USub`.
		"""
		return node.op

	@staticmethod
	def operand(node: hasDOToperand) -> ast.expr:
		"""Read the `operand` field of an AST `class`.

		For `ast.UnaryOp`, the method returns `ast.expr`.
		"""
		return node.operand

	@staticmethod
	def ops(node: hasDOTops) -> Sequence[ast.cmpop]:
		"""Read the `ops` field of an AST `class`.

		For `ast.Compare`, the method returns `Sequence[ast.cmpop]`.
		"""
		return node.ops

	@staticmethod
	def optional_vars(node: hasDOToptional_vars) -> ast.expr | None:
		"""Read the `optional_vars` field of an AST `class`.

		For `ast.withitem`, the method returns `ast.expr | None`.
		"""
		return node.optional_vars

	@staticmethod
	@overload
	def orelse(node: hasDOTorelse_expr) -> ast.expr:
		"""Read the `orelse` field of an AST `class`.

		For `ast.IfExp`, the method returns `ast.expr`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	@overload
	def orelse(node: hasDOTorelse_list_stmt) -> Sequence[ast.stmt]:
		"""Read the `orelse` field of an AST `class`.

		For `ast.AsyncFor`, `ast.For`, `ast.If`, `ast.Try`, `ast.TryStar`, and `ast.While`, the method
		returns `Sequence[ast.stmt]`.

		The subclasses of `ast.stmt` are `ast.AnnAssign`, `ast.Assert`, `ast.Assign`, `ast.AsyncFor`,
		`ast.AsyncFunctionDef`, `ast.AsyncWith`, `ast.AugAssign`, `ast.Break`, `ast.ClassDef`,
		`ast.Continue`, `ast.Delete`, `ast.Expr`, `ast.For`, `ast.FunctionDef`, `ast.Global`,
		`ast.If`, `ast.Import`, `ast.ImportFrom`, `ast.Match`, `ast.Nonlocal`, `ast.Pass`,
		`ast.Raise`, `ast.Return`, `ast.Try`, `ast.TryStar`, `ast.TypeAlias`, `ast.While`, and
		`ast.With`.
		"""

	@staticmethod
	def orelse(node: hasDOTorelse) -> ast.expr | Sequence[ast.stmt]:
		"""Read the `orelse` field of an AST `class`.

		For `ast.IfExp`, the method returns `ast.expr`.

		For `ast.AsyncFor`, `ast.For`, `ast.If`, `ast.Try`, `ast.TryStar`, and `ast.While`, the method
		returns `Sequence[ast.stmt]`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.

		The subclasses of `ast.stmt` are `ast.AnnAssign`, `ast.Assert`, `ast.Assign`, `ast.AsyncFor`,
		`ast.AsyncFunctionDef`, `ast.AsyncWith`, `ast.AugAssign`, `ast.Break`, `ast.ClassDef`,
		`ast.Continue`, `ast.Delete`, `ast.Expr`, `ast.For`, `ast.FunctionDef`, `ast.Global`,
		`ast.If`, `ast.Import`, `ast.ImportFrom`, `ast.Match`, `ast.Nonlocal`, `ast.Pass`,
		`ast.Raise`, `ast.Return`, `ast.Try`, `ast.TryStar`, `ast.TypeAlias`, `ast.While`, and
		`ast.With`.
		"""
		return node.orelse

	@staticmethod
	@overload
	def pattern(node: hasDOTpattern_pattern) -> ast.pattern:
		"""Read the `pattern` field of an AST `class`.

		For `ast.match_case`, the method returns `ast.pattern`.

		The subclasses of `ast.pattern` are `ast.MatchAs`, `ast.MatchClass`, `ast.MatchMapping`,
		`ast.MatchOr`, `ast.MatchSequence`, `ast.MatchSingleton`, `ast.MatchStar`, and
		`ast.MatchValue`.
		"""

	@staticmethod
	@overload
	def pattern(node: hasDOTpattern_patternOrNone) -> ast.pattern | None:
		"""Read the `pattern` field of an AST `class`.

		For `ast.MatchAs`, the method returns `ast.pattern | None`.

		The subclasses of `ast.pattern` are `ast.MatchAs`, `ast.MatchClass`, `ast.MatchMapping`,
		`ast.MatchOr`, `ast.MatchSequence`, `ast.MatchSingleton`, `ast.MatchStar`, and
		`ast.MatchValue`.
		"""

	@staticmethod
	def pattern(node: hasDOTpattern) -> ast.pattern | None:
		"""Read the `pattern` field of an AST `class`.

		For `ast.match_case`, the method returns `ast.pattern`.

		For `ast.MatchAs`, the method returns `ast.pattern | None`.

		The subclasses of `ast.pattern` are `ast.MatchAs`, `ast.MatchClass`, `ast.MatchMapping`,
		`ast.MatchOr`, `ast.MatchSequence`, `ast.MatchSingleton`, `ast.MatchStar`, and
		`ast.MatchValue`.
		"""
		return node.pattern

	@staticmethod
	def patterns(node: hasDOTpatterns) -> Sequence[ast.pattern]:
		"""Read the `patterns` field of an AST `class`.

		For `ast.MatchClass`, `ast.MatchMapping`, `ast.MatchOr`, and `ast.MatchSequence`, the method
		returns `Sequence[ast.pattern]`.
		"""
		return node.patterns

	@staticmethod
	def posonlyargs(node: hasDOTposonlyargs) -> list[ast.arg]:
		"""Read the `posonlyargs` field of an AST `class`.

		For `ast.arguments`, the method returns `list[ast.arg]`.
		"""
		return node.posonlyargs

	@staticmethod
	def rest(node: hasDOTrest) -> builtins.str | None:
		"""Read the `rest` field of an AST `class`.

		For `ast.MatchMapping`, the method returns `builtins.str | None`.
		"""
		return node.rest

	@staticmethod
	@overload
	def returns(node: hasDOTreturns_expr) -> ast.expr:
		"""Read the `returns` field of an AST `class`.

		For `ast.FunctionType`, the method returns `ast.expr`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	@overload
	def returns(node: hasDOTreturns_exprOrNone) -> ast.expr | None:
		"""Read the `returns` field of an AST `class`.

		For `ast.AsyncFunctionDef` and `ast.FunctionDef`, the method returns `ast.expr | None`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	def returns(node: hasDOTreturns) -> ast.expr | None:
		"""Read the `returns` field of an AST `class`.

		For `ast.FunctionType`, the method returns `ast.expr`.

		For `ast.AsyncFunctionDef` and `ast.FunctionDef`, the method returns `ast.expr | None`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""
		return node.returns

	@staticmethod
	def right(node: hasDOTright) -> ast.expr:
		"""Read the `right` field of an AST `class`.

		For `ast.BinOp`, the method returns `ast.expr`.
		"""
		return node.right

	@staticmethod
	def simple(node: hasDOTsimple) -> int:
		"""Read the `simple` field of an AST `class`.

		For `ast.AnnAssign`, the method returns `int`.
		"""
		return node.simple

	@staticmethod
	def slice(node: hasDOTslice) -> ast.expr:
		"""Read the `slice` field of an AST `class`.

		For `ast.Subscript`, the method returns `ast.expr`.
		"""
		return node.slice

	@staticmethod
	def step(node: hasDOTstep) -> ast.expr | None:
		"""Read the `step` field of an AST `class`.

		For `ast.Slice`, the method returns `ast.expr | None`.
		"""
		return node.step

	@staticmethod
	def str(node: hasDOTstr) -> builtins.str:
		"""Read the `str` field of an AST `class`.

		For `ast.Interpolation`, the method returns `builtins.str`.
		"""
		return node.str

	@staticmethod
	def subject(node: hasDOTsubject) -> ast.expr:
		"""Read the `subject` field of an AST `class`.

		For `ast.Match`, the method returns `ast.expr`.
		"""
		return node.subject

	@staticmethod
	def tag(node: hasDOTtag) -> builtins.str:
		"""Read the `tag` field of an AST `class`.

		For `ast.TypeIgnore`, the method returns `builtins.str`.
		"""
		return node.tag

	@staticmethod
	@overload
	def target(node: hasDOTtarget_expr) -> ast.expr:
		"""Read the `target` field of an AST `class`.

		For `ast.AsyncFor`, `ast.comprehension`, and `ast.For`, the method returns `ast.expr`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	@overload
	def target(node: hasDOTtarget_Name) -> ast.Name:
		"""Read the `target` field of an AST `class`.

		For `ast.NamedExpr`, the method returns `ast.Name`.
		"""

	@staticmethod
	@overload
	def target(node: hasDOTtarget_NameOrAttributeOrSubscript) -> ast.Name | ast.Attribute | ast.Subscript:
		"""Read the `target` field of an AST `class`.

		For `ast.AnnAssign` and `ast.AugAssign`, the method returns
		`ast.Name | ast.Attribute | ast.Subscript`.
		"""

	@staticmethod
	def target(node: hasDOTtarget) -> ast.Attribute | ast.expr | ast.Name | ast.Subscript:
		"""Read the `target` field of an AST `class`.

		For `ast.AsyncFor`, `ast.comprehension`, and `ast.For`, the method returns `ast.expr`.

		For `ast.NamedExpr`, the method returns `ast.Name`.

		For `ast.AnnAssign` and `ast.AugAssign`, the method returns
		`ast.Name | ast.Attribute | ast.Subscript`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""
		return node.target

	@staticmethod
	def targets(node: hasDOTtargets) -> Sequence[ast.expr]:
		"""Read the `targets` field of an AST `class`.

		For `ast.Assign` and `ast.Delete`, the method returns `Sequence[ast.expr]`.
		"""
		return node.targets

	@staticmethod
	def test(node: hasDOTtest) -> ast.expr:
		"""Read the `test` field of an AST `class`.

		For `ast.Assert`, `ast.If`, `ast.IfExp`, and `ast.While`, the method returns `ast.expr`.
		"""
		return node.test

	@staticmethod
	def type(node: hasDOTtype) -> ast.expr | None:
		"""Read the `type` field of an AST `class`.

		For `ast.ExceptHandler`, the method returns `ast.expr | None`.
		"""
		return node.type

	@staticmethod
	def type_comment(node: hasDOTtype_comment) -> builtins.str | None:
		"""Read the `type_comment` field of an AST `class`.

		For `ast.arg`, `ast.Assign`, `ast.AsyncFor`, `ast.AsyncFunctionDef`, `ast.AsyncWith`,
		`ast.For`, `ast.FunctionDef`, and `ast.With`, the method returns `builtins.str | None`.
		"""
		return node.type_comment

	@staticmethod
	def type_ignores(node: hasDOTtype_ignores) -> list[ast.TypeIgnore]:
		"""Read the `type_ignores` field of an AST `class`.

		For `ast.Module`, the method returns `list[ast.TypeIgnore]`.
		"""
		return node.type_ignores

	@staticmethod
	def type_params(node: hasDOTtype_params) -> Sequence[ast.type_param]:
		"""Read the `type_params` field of an AST `class`.

		For `ast.AsyncFunctionDef`, `ast.ClassDef`, `ast.FunctionDef`, and `ast.TypeAlias`, the method
		returns `Sequence[ast.type_param]`.
		"""
		return node.type_params

	@staticmethod
	def upper(node: hasDOTupper) -> ast.expr | None:
		"""Read the `upper` field of an AST `class`.

		For `ast.Slice`, the method returns `ast.expr | None`.
		"""
		return node.upper

	@staticmethod
	@overload
	def value(node: hasDOTvalue_ast_ConstantValue) -> ast_ConstantValue:
		"""Read the `value` field of an AST `class`.

		For `ast.Constant`, the method returns `ast_ConstantValue`.
		"""

	@staticmethod
	@overload
	def value(node: hasDOTvalue_boolOrNone) -> bool | None:
		"""Read the `value` field of an AST `class`.

		For `ast.MatchSingleton`, the method returns `bool | None`.
		"""

	@staticmethod
	@overload
	def value(node: hasDOTvalue_expr) -> ast.expr:
		"""Read the `value` field of an AST `class`.

		For `ast.Assign`, `ast.Attribute`, `ast.AugAssign`, `ast.Await`, `ast.DictComp`, `ast.Expr`,
		`ast.FormattedValue`, `ast.Interpolation`, `ast.keyword`, `ast.MatchValue`, `ast.NamedExpr`,
		`ast.Starred`, `ast.Subscript`, `ast.TypeAlias`, and `ast.YieldFrom`, the method returns
		`ast.expr`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	@overload
	def value(node: hasDOTvalue_exprOrNone) -> ast.expr | None:
		"""Read the `value` field of an AST `class`.

		For `ast.AnnAssign`, `ast.Return`, and `ast.Yield`, the method returns `ast.expr | None`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""

	@staticmethod
	def value(node: hasDOTvalue) -> ast.expr | ast_ConstantValue | bool | None:
		"""Read the `value` field of an AST `class`.

		For `ast.Constant`, the method returns `ast_ConstantValue`.

		For `ast.MatchSingleton`, the method returns `bool | None`.

		For `ast.Assign`, `ast.Attribute`, `ast.AugAssign`, `ast.Await`, `ast.DictComp`, `ast.Expr`,
		`ast.FormattedValue`, `ast.Interpolation`, `ast.keyword`, `ast.MatchValue`, `ast.NamedExpr`,
		`ast.Starred`, `ast.Subscript`, `ast.TypeAlias`, and `ast.YieldFrom`, the method returns
		`ast.expr`.

		For `ast.AnnAssign`, `ast.Return`, and `ast.Yield`, the method returns `ast.expr | None`.

		The subclasses of `ast.expr` are `ast.Attribute`, `ast.Await`, `ast.BinOp`, `ast.BoolOp`,
		`ast.Call`, `ast.Compare`, `ast.Constant`, `ast.Dict`, `ast.DictComp`, `ast.FormattedValue`,
		`ast.GeneratorExp`, `ast.IfExp`, `ast.Interpolation`, `ast.JoinedStr`, `ast.Lambda`,
		`ast.List`, `ast.ListComp`, `ast.Name`, `ast.NamedExpr`, `ast.Set`, `ast.SetComp`,
		`ast.Slice`, `ast.Starred`, `ast.Subscript`, `ast.TemplateStr`, `ast.Tuple`, `ast.UnaryOp`,
		`ast.Yield`, and `ast.YieldFrom`.
		"""
		return node.value

	@staticmethod
	def values(node: hasDOTvalues) -> Sequence[ast.expr]:
		"""Read the `values` field of an AST `class`.

		For `ast.BoolOp`, `ast.Dict`, `ast.JoinedStr`, and `ast.TemplateStr`, the method returns
		`Sequence[ast.expr]`.
		"""
		return node.values

	@staticmethod
	def vararg(node: hasDOTvararg) -> ast.arg | None:
		"""Read the `vararg` field of an AST `class`.

		For `ast.arguments`, the method returns `ast.arg | None`.
		"""
		return node.vararg
