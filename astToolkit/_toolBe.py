"""Automatically generated file, so changes may be overwritten."""
from __future__ import annotations

from operator import call
from typing import TYPE_CHECKING
import ast
import sys

if TYPE_CHECKING:
    from collections.abc import Callable, Sequence
    from typing import Any, TypeIs

class Be:
    """A comprehensive suite of functions for AST class identification and type narrowing.

    `class` `Be` has a method for each `ast.AST` subclass, also called "node type", to perform type
    checking while enabling compile-time type narrowing through `TypeIs` annotations. This tool
    forms the foundation of type-safe AST analysis and transformation throughout astToolkit.

    Each method takes an `ast.AST` node and returns a `TypeIs` that confirms both runtime type
    safety and enables static type checkers to narrow the node type in conditional contexts. This
    eliminates the need for unsafe casting while providing comprehensive coverage of Python's AST
    node hierarchy.

    Methods correspond directly to Python AST node types, following the naming convention of the AST
    classes themselves. Coverage includes expression nodes (`Add`, `Call`, `Name`), statement nodes
    (`Assign`, `FunctionDef`, `Return`), operator nodes (`And`, `Or`, `Not`), and structural nodes
    (`Module`, `arguments`, `keyword`).

    The `class` is the primary type-checker in the antecedent-action pattern, where predicates
    identify target nodes and actions, uh... act on nodes and their attributes. Type guards from
    this class are commonly used as building blocks in `IfThis` predicates and directly as
    `findThis` parameters in visitor classes.

    Parameters
    ----------
    node: ast.AST
        AST node to test for specific type membership

    Returns
    -------
    typeIs: TypeIs
        `TypeIs` enabling both runtime validation and static type narrowing

    Examples
    --------
    Type-safe node processing with automatic type narrowing:

    ```python
        if Be.FunctionDef(node):
            functionName = node.name  # Type-safe access to name attribute parameterCount =
            len(node.args.args)
    ```

    Using type guards in visitor patterns:

    ```python
        NodeTourist(Be.Return, Then.extractIt(DOT.value)).visit(functionNode)
    ```

    Type-safe access to attributes of specific node types:

    ```python
        if Be.Call(node) and Be.Name(node.func):
            callableName = node.func.id  # Type-safe access to function name
    ```
    """

    @staticmethod
    def at(index: int, predicate: Callable[[ast.AST], bool]) -> Callable[[Sequence[ast.AST]], bool]:

        def workhorse(node: Sequence[ast.AST]) -> bool:
            return predicate(node[index])
        return workhorse

    @staticmethod
    def Add(node: ast.AST) -> TypeIs[ast.Add]:
        """`Be.Add` matches `class` `ast.Add`.

        This `class` is associated with Python delimiters '+=' and Python operators '+'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.Add)

    @call
    class alias:
        """`Be.alias` matches `class` `ast.alias`.

        This `class` is associated with Python keywords `as`.
        It is a subclass of `ast.AST`.

        Its AST fields are
        - `name : str`
        - `asname : str | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.alias]:
            return isinstance(node, ast.alias)

        @staticmethod
        def nameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.alias]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.alias]:
                return isinstance(node, ast.alias) and attributeCondition(node.name)
            return workhorse

        @staticmethod
        def asnameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.alias]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.alias]:
                return isinstance(node, ast.alias) and attributeCondition(node.asname)
            return workhorse

    @staticmethod
    def And(node: ast.AST) -> TypeIs[ast.And]:
        """`Be.And` matches `class` `ast.And`.

        This `class` is associated with Python keywords `and`.
        It is a subclass of `ast.boolop`.

        It has no AST fields.
        """
        return isinstance(node, ast.And)

    @call
    class AnnAssign:
        """`Be.AnnAssign`, ***Ann***otated ***Assign***ment, matches `class` `ast.AnnAssign`.

        This `class` is associated with Python delimiters ':, ='.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `target : ast.Name | ast.Attribute | ast.Subscript`
        - `annotation : ast.expr`
        - `value : ast.expr | None`
        - `simple : int`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.AnnAssign]:
            return isinstance(node, ast.AnnAssign)

        @staticmethod
        def targetIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AnnAssign]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AnnAssign]:
                return isinstance(node, ast.AnnAssign) and attributeCondition(node.target)
            return workhorse

        @staticmethod
        def annotationIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AnnAssign]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AnnAssign]:
                return isinstance(node, ast.AnnAssign) and attributeCondition(node.annotation)
            return workhorse

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AnnAssign]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AnnAssign]:
                return isinstance(node, ast.AnnAssign) and attributeCondition(node.value)
            return workhorse

        @staticmethod
        def simpleIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AnnAssign]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AnnAssign]:
                return isinstance(node, ast.AnnAssign) and attributeCondition(node.simple)
            return workhorse

    @call
    class arg:
        """`Be.arg`, ***arg***ument, matches `class` `ast.arg`.

        It is a subclass of `ast.AST`.

        Its AST fields are
        - `arg : str`
        - `annotation : ast.expr | None`
        - `type_comment : str | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.arg]:
            return isinstance(node, ast.arg)

        @staticmethod
        def argIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.arg]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.arg]:
                return isinstance(node, ast.arg) and attributeCondition(node.arg)
            return workhorse

        @staticmethod
        def annotationIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.arg]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.arg]:
                return isinstance(node, ast.arg) and attributeCondition(node.annotation)
            return workhorse

        @staticmethod
        def type_commentIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.arg]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.arg]:
                return isinstance(node, ast.arg) and attributeCondition(node.type_comment)
            return workhorse

    @call
    class arguments:
        """`Be.arguments` matches `class` `ast.arguments`.

        This `class` is associated with Python delimiters ','.
        It is a subclass of `ast.AST`.

        Its AST fields are
        - `posonlyargs : list[ast.arg]`
        - `args : list[ast.arg]`
        - `vararg : ast.arg | None`
        - `kwonlyargs : list[ast.arg]`
        - `kw_defaults : Sequence[ast.expr | None]`
        - `kwarg : ast.arg | None`
        - `defaults : Sequence[ast.expr]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.arguments]:
            return isinstance(node, ast.arguments)

        @staticmethod
        def posonlyargsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.arguments]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.arguments]:
                return isinstance(node, ast.arguments) and attributeCondition(node.posonlyargs)
            return workhorse

        @staticmethod
        def argsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.arguments]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.arguments]:
                return isinstance(node, ast.arguments) and attributeCondition(node.args)
            return workhorse

        @staticmethod
        def varargIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.arguments]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.arguments]:
                return isinstance(node, ast.arguments) and attributeCondition(node.vararg)
            return workhorse

        @staticmethod
        def kwonlyargsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.arguments]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.arguments]:
                return isinstance(node, ast.arguments) and attributeCondition(node.kwonlyargs)
            return workhorse

        @staticmethod
        def kw_defaultsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.arguments]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.arguments]:
                return isinstance(node, ast.arguments) and attributeCondition(node.kw_defaults)
            return workhorse

        @staticmethod
        def kwargIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.arguments]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.arguments]:
                return isinstance(node, ast.arguments) and attributeCondition(node.kwarg)
            return workhorse

        @staticmethod
        def defaultsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.arguments]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.arguments]:
                return isinstance(node, ast.arguments) and attributeCondition(node.defaults)
            return workhorse

    @call
    class Assert:
        """`Be.Assert` matches `class` `ast.Assert`.

        This `class` is associated with Python keywords `assert`.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `test : ast.expr`
        - `msg : ast.expr | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Assert]:
            return isinstance(node, ast.Assert)

        @staticmethod
        def testIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Assert]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Assert]:
                return isinstance(node, ast.Assert) and attributeCondition(node.test)
            return workhorse

        @staticmethod
        def msgIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Assert]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Assert]:
                return isinstance(node, ast.Assert) and attributeCondition(node.msg)
            return workhorse

    @call
    class Assign:
        """`Be.Assign` matches `class` `ast.Assign`.

        This `class` is associated with Python delimiters '='.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `targets : Sequence[ast.expr]`
        - `value : ast.expr`
        - `type_comment : str | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Assign]:
            return isinstance(node, ast.Assign)

        @staticmethod
        def targetsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Assign]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Assign]:
                return isinstance(node, ast.Assign) and attributeCondition(node.targets)
            return workhorse

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Assign]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Assign]:
                return isinstance(node, ast.Assign) and attributeCondition(node.value)
            return workhorse

        @staticmethod
        def type_commentIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Assign]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Assign]:
                return isinstance(node, ast.Assign) and attributeCondition(node.type_comment)
            return workhorse

    @staticmethod
    def AST(node: ast.AST) -> TypeIs[ast.AST]:
        """`Be.AST`, Abstract Syntax Tree, matches any of `class` `ast.AST` | `ast.alias` | `ast.arg` | `ast.arguments` | `ast.boolop` | `ast.cmpop` | `ast.comprehension` | `ast.excepthandler` | `ast.expr` | `ast.expr_context` | `ast.keyword` | `ast.match_case` | `ast.mod` | `ast.operator` | `ast.pattern` | `ast.slice` | `ast.stmt` | `ast.type_ignore` | `ast.type_param` | `ast.unaryop` | `ast.withitem`.

        It is a subclass of `ast.object`.

        It has no AST fields.
        """
        return isinstance(node, ast.AST)

    @call
    class AsyncFor:
        """`Be.AsyncFor`, ***Async***hronous For loop, matches `class` `ast.AsyncFor`.

        This `class` is associated with Python keywords `async for` and Python delimiters ':'.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `target : ast.expr`
        - `iter : ast.expr`
        - `body : Sequence[ast.stmt]`
        - `orelse : Sequence[ast.stmt]`
        - `type_comment : str | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.AsyncFor]:
            return isinstance(node, ast.AsyncFor)

        @staticmethod
        def targetIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFor]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFor]:
                return isinstance(node, ast.AsyncFor) and attributeCondition(node.target)
            return workhorse

        @staticmethod
        def iterIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFor]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFor]:
                return isinstance(node, ast.AsyncFor) and attributeCondition(node.iter)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFor]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFor]:
                return isinstance(node, ast.AsyncFor) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def orelseIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFor]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFor]:
                return isinstance(node, ast.AsyncFor) and attributeCondition(node.orelse)
            return workhorse

        @staticmethod
        def type_commentIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFor]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFor]:
                return isinstance(node, ast.AsyncFor) and attributeCondition(node.type_comment)
            return workhorse

    @call
    class AsyncFunctionDef:
        """`Be.AsyncFunctionDef`, ***Async***hronous Function ***Def***inition, matches `class` `ast.AsyncFunctionDef`.

        This `class` is associated with Python keywords `async def` and Python delimiters ':'.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `name : str`
        - `args : ast.arguments`
        - `body : Sequence[ast.stmt]`
        - `decorator_list : Sequence[ast.expr]`
        - `returns : ast.expr | None`
        - `type_comment : str | None`
        - `type_params : Sequence[ast.type_param]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.AsyncFunctionDef]:
            return isinstance(node, ast.AsyncFunctionDef)

        @staticmethod
        def nameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFunctionDef]:
                return isinstance(node, ast.AsyncFunctionDef) and attributeCondition(node.name)
            return workhorse

        @staticmethod
        def argsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFunctionDef]:
                return isinstance(node, ast.AsyncFunctionDef) and attributeCondition(node.args)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFunctionDef]:
                return isinstance(node, ast.AsyncFunctionDef) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def decorator_listIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFunctionDef]:
                return isinstance(node, ast.AsyncFunctionDef) and attributeCondition(node.decorator_list)
            return workhorse

        @staticmethod
        def returnsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFunctionDef]:
                return isinstance(node, ast.AsyncFunctionDef) and attributeCondition(node.returns)
            return workhorse

        @staticmethod
        def type_commentIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFunctionDef]:
                return isinstance(node, ast.AsyncFunctionDef) and attributeCondition(node.type_comment)
            return workhorse

        @staticmethod
        def type_paramsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncFunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncFunctionDef]:
                return isinstance(node, ast.AsyncFunctionDef) and attributeCondition(node.type_params)
            return workhorse

    @call
    class AsyncWith:
        """`Be.AsyncWith`, ***Async***hronous With statement, matches `class` `ast.AsyncWith`.

        This `class` is associated with Python keywords `async with` and Python delimiters ':'.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `items : list[ast.withitem]`
        - `body : Sequence[ast.stmt]`
        - `type_comment : str | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.AsyncWith]:
            return isinstance(node, ast.AsyncWith)

        @staticmethod
        def itemsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncWith]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncWith]:
                return isinstance(node, ast.AsyncWith) and attributeCondition(node.items)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncWith]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncWith]:
                return isinstance(node, ast.AsyncWith) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def type_commentIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AsyncWith]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AsyncWith]:
                return isinstance(node, ast.AsyncWith) and attributeCondition(node.type_comment)
            return workhorse

    @call
    class Attribute:
        """`Be.Attribute` matches `class` `ast.Attribute`.

        This `class` is associated with Python delimiters '.'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `value : ast.expr`
        - `attr : str`
        - `ctx : ast.expr_context`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Attribute]:
            return isinstance(node, ast.Attribute)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Attribute]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Attribute]:
                return isinstance(node, ast.Attribute) and attributeCondition(node.value)
            return workhorse

        @staticmethod
        def attrIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Attribute]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Attribute]:
                return isinstance(node, ast.Attribute) and attributeCondition(node.attr)
            return workhorse

        @staticmethod
        def ctxIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Attribute]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Attribute]:
                return isinstance(node, ast.Attribute) and attributeCondition(node.ctx)
            return workhorse

    @call
    class AugAssign:
        """`Be.AugAssign`, ***Aug***mented ***Assign***ment, matches `class` `ast.AugAssign`.

        This `class` is associated with Python delimiters '+=, -=, *=, @=, /=, //=, %=, **=, |=, &=, ^=, <<=, >>='.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `target : ast.Name | ast.Attribute | ast.Subscript`
        - `op : ast.operator`
        - `value : ast.expr`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.AugAssign]:
            return isinstance(node, ast.AugAssign)

        @staticmethod
        def targetIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AugAssign]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AugAssign]:
                return isinstance(node, ast.AugAssign) and attributeCondition(node.target)
            return workhorse

        @staticmethod
        def opIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AugAssign]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AugAssign]:
                return isinstance(node, ast.AugAssign) and attributeCondition(node.op)
            return workhorse

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.AugAssign]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.AugAssign]:
                return isinstance(node, ast.AugAssign) and attributeCondition(node.value)
            return workhorse

    @call
    class Await:
        """`Be.Await`, ***Await*** the asynchronous operation, matches `class` `ast.Await`.

        This `class` is associated with Python keywords `await`.
        It is a subclass of `ast.expr`.

        Its AST field is `value : ast.expr`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Await]:
            return isinstance(node, ast.Await)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Await]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Await]:
                return isinstance(node, ast.Await) and attributeCondition(node.value)
            return workhorse

    @call
    class BinOp:
        """`Be.BinOp`, ***Bin***ary ***Op***eration, matches `class` `ast.BinOp`.

        It is a subclass of `ast.expr`.

        Its AST fields are
        - `left : ast.expr`
        - `op : ast.operator`
        - `right : ast.expr`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.BinOp]:
            return isinstance(node, ast.BinOp)

        @staticmethod
        def leftIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.BinOp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.BinOp]:
                return isinstance(node, ast.BinOp) and attributeCondition(node.left)
            return workhorse

        @staticmethod
        def opIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.BinOp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.BinOp]:
                return isinstance(node, ast.BinOp) and attributeCondition(node.op)
            return workhorse

        @staticmethod
        def rightIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.BinOp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.BinOp]:
                return isinstance(node, ast.BinOp) and attributeCondition(node.right)
            return workhorse

    @staticmethod
    def BitAnd(node: ast.AST) -> TypeIs[ast.BitAnd]:
        """`Be.BitAnd`, ***Bit***wise And, matches `class` `ast.BitAnd`.

        This `class` is associated with Python operators '&'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.BitAnd)

    @staticmethod
    def BitOr(node: ast.AST) -> TypeIs[ast.BitOr]:
        """`Be.BitOr`, ***Bit***wise Or, matches `class` `ast.BitOr`.

        This `class` is associated with Python operators '|'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.BitOr)

    @staticmethod
    def BitXor(node: ast.AST) -> TypeIs[ast.BitXor]:
        """`Be.BitXor`, ***Bit***wise e***X***clusive Or, matches `class` `ast.BitXor`.

        This `class` is associated with Python operators '^'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.BitXor)

    @call
    class BoolOp:
        """`Be.BoolOp`, ***Bool***ean ***Op***eration, matches `class` `ast.BoolOp`.

        It is a subclass of `ast.expr`.

        Its AST fields are
        - `op : ast.boolop`
        - `values : Sequence[ast.expr]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.BoolOp]:
            return isinstance(node, ast.BoolOp)

        @staticmethod
        def opIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.BoolOp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.BoolOp]:
                return isinstance(node, ast.BoolOp) and attributeCondition(node.op)
            return workhorse

        @staticmethod
        def valuesIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.BoolOp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.BoolOp]:
                return isinstance(node, ast.BoolOp) and attributeCondition(node.values)
            return workhorse

    @staticmethod
    def boolop(node: ast.AST) -> TypeIs[ast.boolop]:
        """`Be.boolop`, ***bool***ean ***op***erator, matches any of `class` `ast.boolop` | `ast.And` | `ast.Or`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.boolop)

    @staticmethod
    def Break(node: ast.AST) -> TypeIs[ast.Break]:
        """`Be.Break` matches `class` `ast.Break`.

        This `class` is associated with Python keywords `break`.
        It is a subclass of `ast.stmt`.

        It has no AST fields.
        """
        return isinstance(node, ast.Break)

    @call
    class Call:
        """`Be.Call` matches `class` `ast.Call`.

        This `class` is associated with Python delimiters '()'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `func : ast.expr`
        - `args : Sequence[ast.expr]`
        - `keywords : list[ast.keyword]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Call]:
            return isinstance(node, ast.Call)

        @staticmethod
        def funcIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Call]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Call]:
                return isinstance(node, ast.Call) and attributeCondition(node.func)
            return workhorse

        @staticmethod
        def argsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Call]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Call]:
                return isinstance(node, ast.Call) and attributeCondition(node.args)
            return workhorse

        @staticmethod
        def keywordsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Call]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Call]:
                return isinstance(node, ast.Call) and attributeCondition(node.keywords)
            return workhorse

    @call
    class ClassDef:
        """`Be.ClassDef`, ***Class*** ***Def***inition, matches `class` `ast.ClassDef`.

        This `class` is associated with Python keywords `class` and Python delimiters ':'.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `name : str`
        - `bases : Sequence[ast.expr]`
        - `keywords : list[ast.keyword]`
        - `body : Sequence[ast.stmt]`
        - `decorator_list : Sequence[ast.expr]`
        - `type_params : Sequence[ast.type_param]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.ClassDef]:
            return isinstance(node, ast.ClassDef)

        @staticmethod
        def nameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ClassDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ClassDef]:
                return isinstance(node, ast.ClassDef) and attributeCondition(node.name)
            return workhorse

        @staticmethod
        def basesIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ClassDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ClassDef]:
                return isinstance(node, ast.ClassDef) and attributeCondition(node.bases)
            return workhorse

        @staticmethod
        def keywordsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ClassDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ClassDef]:
                return isinstance(node, ast.ClassDef) and attributeCondition(node.keywords)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ClassDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ClassDef]:
                return isinstance(node, ast.ClassDef) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def decorator_listIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ClassDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ClassDef]:
                return isinstance(node, ast.ClassDef) and attributeCondition(node.decorator_list)
            return workhorse

        @staticmethod
        def type_paramsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ClassDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ClassDef]:
                return isinstance(node, ast.ClassDef) and attributeCondition(node.type_params)
            return workhorse

    @staticmethod
    def cmpop(node: ast.AST) -> TypeIs[ast.cmpop]:
        """`Be.cmpop`, ***c***o***mp***arison ***op***erator, matches any of `class` `ast.cmpop` | `ast.Eq` | `ast.Gt` | `ast.GtE` | `ast.In` | `ast.Is` | `ast.IsNot` | `ast.Lt` | `ast.LtE` | `ast.NotEq` | `ast.NotIn`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.cmpop)

    @call
    class Compare:
        """`Be.Compare` matches `class` `ast.Compare`.

        It is a subclass of `ast.expr`.

        Its AST fields are
        - `left : ast.expr`
        - `ops : Sequence[ast.cmpop]`
        - `comparators : Sequence[ast.expr]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Compare]:
            return isinstance(node, ast.Compare)

        @staticmethod
        def leftIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Compare]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Compare]:
                return isinstance(node, ast.Compare) and attributeCondition(node.left)
            return workhorse

        @staticmethod
        def opsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Compare]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Compare]:
                return isinstance(node, ast.Compare) and attributeCondition(node.ops)
            return workhorse

        @staticmethod
        def comparatorsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Compare]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Compare]:
                return isinstance(node, ast.Compare) and attributeCondition(node.comparators)
            return workhorse

    @call
    class comprehension:
        """`Be.comprehension` matches `class` `ast.comprehension`.

        It is a subclass of `ast.AST`.

        Its AST fields are
        - `target : ast.expr`
        - `iter : ast.expr`
        - `ifs : Sequence[ast.expr]`
        - `is_async : int`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.comprehension]:
            return isinstance(node, ast.comprehension)

        @staticmethod
        def targetIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.comprehension]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.comprehension]:
                return isinstance(node, ast.comprehension) and attributeCondition(node.target)
            return workhorse

        @staticmethod
        def iterIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.comprehension]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.comprehension]:
                return isinstance(node, ast.comprehension) and attributeCondition(node.iter)
            return workhorse

        @staticmethod
        def ifsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.comprehension]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.comprehension]:
                return isinstance(node, ast.comprehension) and attributeCondition(node.ifs)
            return workhorse

        @staticmethod
        def is_asyncIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.comprehension]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.comprehension]:
                return isinstance(node, ast.comprehension) and attributeCondition(node.is_async)
            return workhorse

    @call
    class Constant:
        """`Be.Constant` matches `class` `ast.Constant`.

        It is a subclass of `ast.expr`.

        Its AST fields are
        - `value : ast_ConstantValue`
        - `kind : str | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Constant]:
            return isinstance(node, ast.Constant)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Constant]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Constant]:
                return isinstance(node, ast.Constant) and attributeCondition(node.value)
            return workhorse

        @staticmethod
        def kindIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Constant]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Constant]:
                return isinstance(node, ast.Constant) and attributeCondition(node.kind)
            return workhorse

    @staticmethod
    def Continue(node: ast.AST) -> TypeIs[ast.Continue]:
        """`Be.Continue` matches `class` `ast.Continue`.

        This `class` is associated with Python keywords `continue`.
        It is a subclass of `ast.stmt`.

        It has no AST fields.
        """
        return isinstance(node, ast.Continue)

    @staticmethod
    def Del(node: ast.AST) -> TypeIs[ast.Del]:
        """`Be.Del`, ***Del***ete, matches `class` `ast.Del`.

        It is a subclass of `ast.expr_context`.

        It has no AST fields.
        """
        return isinstance(node, ast.Del)

    @call
    class Delete:
        """`Be.Delete` matches `class` `ast.Delete`.

        This `class` is associated with Python keywords `del`.
        It is a subclass of `ast.stmt`.

        Its AST field is `targets : Sequence[ast.expr]`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Delete]:
            return isinstance(node, ast.Delete)

        @staticmethod
        def targetsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Delete]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Delete]:
                return isinstance(node, ast.Delete) and attributeCondition(node.targets)
            return workhorse

    @call
    class Dict:
        """`Be.Dict`, ***Dict***ionary, matches `class` `ast.Dict`.

        This `class` is associated with Python delimiters '{}'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `keys : Sequence[ast.expr | None]`
        - `values : Sequence[ast.expr]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Dict]:
            return isinstance(node, ast.Dict)

        @staticmethod
        def keysIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Dict]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Dict]:
                return isinstance(node, ast.Dict) and attributeCondition(node.keys)
            return workhorse

        @staticmethod
        def valuesIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Dict]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Dict]:
                return isinstance(node, ast.Dict) and attributeCondition(node.values)
            return workhorse

    @call
    class DictComp:
        """`Be.DictComp`, ***Dict***ionary ***c***o***mp***rehension, matches `class` `ast.DictComp`.

        This `class` is associated with Python delimiters '{}'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `key : ast.expr`
        - `value : ast.expr`
        - `generators : list[ast.comprehension]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.DictComp]:
            return isinstance(node, ast.DictComp)

        @staticmethod
        def keyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.DictComp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.DictComp]:
                return isinstance(node, ast.DictComp) and attributeCondition(node.key)
            return workhorse

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.DictComp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.DictComp]:
                return isinstance(node, ast.DictComp) and attributeCondition(node.value)
            return workhorse

        @staticmethod
        def generatorsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.DictComp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.DictComp]:
                return isinstance(node, ast.DictComp) and attributeCondition(node.generators)
            return workhorse

    @staticmethod
    def Div(node: ast.AST) -> TypeIs[ast.Div]:
        """`Be.Div`, ***Div***ision, matches `class` `ast.Div`.

        This `class` is associated with Python delimiters '/=' and Python operators '/'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.Div)

    @staticmethod
    def Eq(node: ast.AST) -> TypeIs[ast.Eq]:
        """`Be.Eq`, is ***Eq***ual to, matches `class` `ast.Eq`.

        This `class` is associated with Python operators '=='.
        It is a subclass of `ast.cmpop`.

        It has no AST fields.
        """
        return isinstance(node, ast.Eq)

    @call
    class ExceptHandler:
        """`Be.ExceptHandler`, ***Except***ion ***Handler***, matches `class` `ast.ExceptHandler`.

        This `class` is associated with Python keywords `except`.
        It is a subclass of `ast.excepthandler`.

        Its AST fields are
        - `type : ast.expr | None`
        - `name : str | None`
        - `body : Sequence[ast.stmt]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.ExceptHandler]:
            return isinstance(node, ast.ExceptHandler)

        @staticmethod
        def typeIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ExceptHandler]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ExceptHandler]:
                return isinstance(node, ast.ExceptHandler) and attributeCondition(node.type)
            return workhorse

        @staticmethod
        def nameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ExceptHandler]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ExceptHandler]:
                return isinstance(node, ast.ExceptHandler) and attributeCondition(node.name)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ExceptHandler]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ExceptHandler]:
                return isinstance(node, ast.ExceptHandler) and attributeCondition(node.body)
            return workhorse

    @staticmethod
    def excepthandler(node: ast.AST) -> TypeIs[ast.excepthandler]:
        """`Be.excepthandler`, ***except***ion ***handler***, matches any of `class` `ast.excepthandler` | `ast.ExceptHandler`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.excepthandler)

    @call
    class Expr:
        """`Be.Expr`, ***Expr***ession, matches `class` `ast.Expr`.

        It is a subclass of `ast.stmt`.

        Its AST field is `value : ast.expr`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Expr]:
            return isinstance(node, ast.Expr)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Expr]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Expr]:
                return isinstance(node, ast.Expr) and attributeCondition(node.value)
            return workhorse

    @staticmethod
    def expr(node: ast.AST) -> TypeIs[ast.expr]:
        """`Be.expr`, ***expr***ession, matches any of `class` `ast.expr` | `ast.Attribute` | `ast.Await` | `ast.BinOp` | `ast.BoolOp` | `ast.Call` | `ast.Compare` | `ast.Constant` | `ast.Dict` | `ast.DictComp` | `ast.FormattedValue` | `ast.GeneratorExp` | `ast.IfExp` | `ast.Interpolation` | `ast.JoinedStr` | `ast.Lambda` | `ast.List` | `ast.ListComp` | `ast.Name` | `ast.NamedExpr` | `ast.Set` | `ast.SetComp` | `ast.Slice` | `ast.Starred` | `ast.Subscript` | `ast.TemplateStr` | `ast.Tuple` | `ast.UnaryOp` | `ast.Yield` | `ast.YieldFrom`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.expr)

    @staticmethod
    def expr_context(node: ast.AST) -> TypeIs[ast.expr_context]:
        """`Be.expr_context`, ***expr***ession ***context***, matches any of `class` `ast.expr_context` | `ast.AugLoad` | `ast.AugStore` | `ast.Del` | `ast.Load` | `ast.Param` | `ast.Store`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.expr_context)

    @call
    class Expression:
        """`Be.Expression` matches `class` `ast.Expression`.

        It is a subclass of `ast.mod`.

        Its AST field is `body : ast.expr`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Expression]:
            return isinstance(node, ast.Expression)

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Expression]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Expression]:
                return isinstance(node, ast.Expression) and attributeCondition(node.body)
            return workhorse

    @staticmethod
    def FloorDiv(node: ast.AST) -> TypeIs[ast.FloorDiv]:
        """`Be.FloorDiv`, Floor ***Div***ision, matches `class` `ast.FloorDiv`.

        This `class` is associated with Python delimiters '//=' and Python operators '//'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.FloorDiv)

    @call
    class For:
        """`Be.For` matches `class` `ast.For`.

        This `class` is associated with Python keywords `for` and Python delimiters ':'.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `target : ast.expr`
        - `iter : ast.expr`
        - `body : Sequence[ast.stmt]`
        - `orelse : Sequence[ast.stmt]`
        - `type_comment : str | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.For]:
            return isinstance(node, ast.For)

        @staticmethod
        def targetIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.For]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.For]:
                return isinstance(node, ast.For) and attributeCondition(node.target)
            return workhorse

        @staticmethod
        def iterIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.For]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.For]:
                return isinstance(node, ast.For) and attributeCondition(node.iter)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.For]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.For]:
                return isinstance(node, ast.For) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def orelseIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.For]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.For]:
                return isinstance(node, ast.For) and attributeCondition(node.orelse)
            return workhorse

        @staticmethod
        def type_commentIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.For]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.For]:
                return isinstance(node, ast.For) and attributeCondition(node.type_comment)
            return workhorse

    @call
    class FormattedValue:
        """`Be.FormattedValue` matches `class` `ast.FormattedValue`.

        This `class` is associated with Python delimiters '{}'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `value : ast.expr`
        - `conversion : int`
        - `format_spec : ast.expr | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.FormattedValue]:
            return isinstance(node, ast.FormattedValue)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FormattedValue]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FormattedValue]:
                return isinstance(node, ast.FormattedValue) and attributeCondition(node.value)
            return workhorse

        @staticmethod
        def conversionIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FormattedValue]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FormattedValue]:
                return isinstance(node, ast.FormattedValue) and attributeCondition(node.conversion)
            return workhorse

        @staticmethod
        def format_specIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FormattedValue]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FormattedValue]:
                return isinstance(node, ast.FormattedValue) and attributeCondition(node.format_spec)
            return workhorse

    @call
    class FunctionDef:
        """`Be.FunctionDef`, Function ***Def***inition, matches `class` `ast.FunctionDef`.

        This `class` is associated with Python keywords `def` and Python delimiters '()'.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `name : str`
        - `args : ast.arguments`
        - `body : Sequence[ast.stmt]`
        - `decorator_list : Sequence[ast.expr]`
        - `returns : ast.expr | None`
        - `type_comment : str | None`
        - `type_params : Sequence[ast.type_param]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.FunctionDef]:
            return isinstance(node, ast.FunctionDef)

        @staticmethod
        def nameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FunctionDef]:
                return isinstance(node, ast.FunctionDef) and attributeCondition(node.name)
            return workhorse

        @staticmethod
        def argsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FunctionDef]:
                return isinstance(node, ast.FunctionDef) and attributeCondition(node.args)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FunctionDef]:
                return isinstance(node, ast.FunctionDef) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def decorator_listIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FunctionDef]:
                return isinstance(node, ast.FunctionDef) and attributeCondition(node.decorator_list)
            return workhorse

        @staticmethod
        def returnsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FunctionDef]:
                return isinstance(node, ast.FunctionDef) and attributeCondition(node.returns)
            return workhorse

        @staticmethod
        def type_commentIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FunctionDef]:
                return isinstance(node, ast.FunctionDef) and attributeCondition(node.type_comment)
            return workhorse

        @staticmethod
        def type_paramsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FunctionDef]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FunctionDef]:
                return isinstance(node, ast.FunctionDef) and attributeCondition(node.type_params)
            return workhorse

    @call
    class FunctionType:
        """`Be.FunctionType`, Function Type, matches `class` `ast.FunctionType`.

        It is a subclass of `ast.mod`.

        Its AST fields are
        - `argtypes : Sequence[ast.expr]`
        - `returns : ast.expr`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.FunctionType]:
            return isinstance(node, ast.FunctionType)

        @staticmethod
        def argtypesIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FunctionType]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FunctionType]:
                return isinstance(node, ast.FunctionType) and attributeCondition(node.argtypes)
            return workhorse

        @staticmethod
        def returnsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.FunctionType]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.FunctionType]:
                return isinstance(node, ast.FunctionType) and attributeCondition(node.returns)
            return workhorse

    @call
    class GeneratorExp:
        """`Be.GeneratorExp`, Generator ***Exp***ression, matches `class` `ast.GeneratorExp`.

        It is a subclass of `ast.expr`.

        Its AST fields are
        - `elt : ast.expr`
        - `generators : list[ast.comprehension]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.GeneratorExp]:
            return isinstance(node, ast.GeneratorExp)

        @staticmethod
        def eltIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.GeneratorExp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.GeneratorExp]:
                return isinstance(node, ast.GeneratorExp) and attributeCondition(node.elt)
            return workhorse

        @staticmethod
        def generatorsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.GeneratorExp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.GeneratorExp]:
                return isinstance(node, ast.GeneratorExp) and attributeCondition(node.generators)
            return workhorse

    @call
    class Global:
        """`Be.Global` matches `class` `ast.Global`.

        This `class` is associated with Python keywords `global`.
        It is a subclass of `ast.stmt`.

        Its AST field is `names : list[str]`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Global]:
            return isinstance(node, ast.Global)

        @staticmethod
        def namesIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Global]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Global]:
                return isinstance(node, ast.Global) and attributeCondition(node.names)
            return workhorse

    @staticmethod
    def Gt(node: ast.AST) -> TypeIs[ast.Gt]:
        """`Be.Gt`, is ***G***reater ***t***han, matches `class` `ast.Gt`.

        This `class` is associated with Python operators '>'.
        It is a subclass of `ast.cmpop`.

        It has no AST fields.
        """
        return isinstance(node, ast.Gt)

    @staticmethod
    def GtE(node: ast.AST) -> TypeIs[ast.GtE]:
        """`Be.GtE`, is ***G***reater ***t***han or ***E***qual to, matches `class` `ast.GtE`.

        This `class` is associated with Python operators '>='.
        It is a subclass of `ast.cmpop`.

        It has no AST fields.
        """
        return isinstance(node, ast.GtE)

    @call
    class If:
        """`Be.If` matches `class` `ast.If`.

        This `class` is associated with Python keywords `if` and Python delimiters ':'.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `test : ast.expr`
        - `body : Sequence[ast.stmt]`
        - `orelse : Sequence[ast.stmt]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.If]:
            return isinstance(node, ast.If)

        @staticmethod
        def testIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.If]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.If]:
                return isinstance(node, ast.If) and attributeCondition(node.test)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.If]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.If]:
                return isinstance(node, ast.If) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def orelseIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.If]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.If]:
                return isinstance(node, ast.If) and attributeCondition(node.orelse)
            return workhorse

    @call
    class IfExp:
        """`Be.IfExp`, If ***Exp***ression, matches `class` `ast.IfExp`.

        This `class` is associated with Python keywords `if`.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `test : ast.expr`
        - `body : ast.expr`
        - `orelse : ast.expr`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.IfExp]:
            return isinstance(node, ast.IfExp)

        @staticmethod
        def testIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.IfExp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.IfExp]:
                return isinstance(node, ast.IfExp) and attributeCondition(node.test)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.IfExp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.IfExp]:
                return isinstance(node, ast.IfExp) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def orelseIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.IfExp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.IfExp]:
                return isinstance(node, ast.IfExp) and attributeCondition(node.orelse)
            return workhorse

    @call
    class Import:
        """`Be.Import` matches `class` `ast.Import`.

        This `class` is associated with Python keywords `import`.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `names : list[ast.alias]`
        - `is_lazy : bool | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Import]:
            return isinstance(node, ast.Import)

        @staticmethod
        def namesIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Import]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Import]:
                return isinstance(node, ast.Import) and attributeCondition(node.names)
            return workhorse
        if sys.version_info >= (3, 15):

            @staticmethod
            def is_lazyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Import]]:

                def workhorse(node: ast.AST) -> TypeIs[ast.Import]:
                    return isinstance(node, ast.Import) and attributeCondition(node.is_lazy)
                return workhorse

    @call
    class ImportFrom:
        """`Be.ImportFrom` matches `class` `ast.ImportFrom`.

        This `class` is associated with Python keywords `import`.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `module : str | None`
        - `names : list[ast.alias]`
        - `level : int`
        - `is_lazy : bool | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.ImportFrom]:
            return isinstance(node, ast.ImportFrom)

        @staticmethod
        def moduleIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ImportFrom]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ImportFrom]:
                return isinstance(node, ast.ImportFrom) and attributeCondition(node.module)
            return workhorse

        @staticmethod
        def namesIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ImportFrom]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ImportFrom]:
                return isinstance(node, ast.ImportFrom) and attributeCondition(node.names)
            return workhorse

        @staticmethod
        def levelIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ImportFrom]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ImportFrom]:
                return isinstance(node, ast.ImportFrom) and attributeCondition(node.level)
            return workhorse
        if sys.version_info >= (3, 15):

            @staticmethod
            def is_lazyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ImportFrom]]:

                def workhorse(node: ast.AST) -> TypeIs[ast.ImportFrom]:
                    return isinstance(node, ast.ImportFrom) and attributeCondition(node.is_lazy)
                return workhorse

    @staticmethod
    def In(node: ast.AST) -> TypeIs[ast.In]:
        """`Be.In` matches `class` `ast.In`.

        This `class` is associated with Python keywords `in`.
        It is a subclass of `ast.cmpop`.

        It has no AST fields.
        """
        return isinstance(node, ast.In)

    @call
    class Interactive:
        """`Be.Interactive`, Interactive mode, matches `class` `ast.Interactive`.

        It is a subclass of `ast.mod`.

        Its AST field is `body : Sequence[ast.stmt]`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Interactive]:
            return isinstance(node, ast.Interactive)

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Interactive]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Interactive]:
                return isinstance(node, ast.Interactive) and attributeCondition(node.body)
            return workhorse

    @call
    class Interpolation:
        """`Be.Interpolation` matches `class` `ast.Interpolation`.

        It is a subclass of `ast.expr`.

        Its AST fields are
        - `value : ast.expr`
        - `str : builtins.str`
        - `conversion : int`
        - `format_spec : ast.expr | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Interpolation]:
            return isinstance(node, ast.Interpolation)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Interpolation]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Interpolation]:
                return isinstance(node, ast.Interpolation) and attributeCondition(node.value)
            return workhorse

        @staticmethod
        def strIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Interpolation]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Interpolation]:
                return isinstance(node, ast.Interpolation) and attributeCondition(node.str)
            return workhorse

        @staticmethod
        def conversionIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Interpolation]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Interpolation]:
                return isinstance(node, ast.Interpolation) and attributeCondition(node.conversion)
            return workhorse

        @staticmethod
        def format_specIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Interpolation]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Interpolation]:
                return isinstance(node, ast.Interpolation) and attributeCondition(node.format_spec)
            return workhorse

    @staticmethod
    def Invert(node: ast.AST) -> TypeIs[ast.Invert]:
        """`Be.Invert` matches `class` `ast.Invert`.

        This `class` is associated with Python operators '~'.
        It is a subclass of `ast.unaryop`.

        It has no AST fields.
        """
        return isinstance(node, ast.Invert)

    @staticmethod
    def Is(node: ast.AST) -> TypeIs[ast.Is]:
        """`Be.Is` matches `class` `ast.Is`.

        This `class` is associated with Python keywords `is`.
        It is a subclass of `ast.cmpop`.

        It has no AST fields.
        """
        return isinstance(node, ast.Is)

    @staticmethod
    def IsNot(node: ast.AST) -> TypeIs[ast.IsNot]:
        """`Be.IsNot` matches `class` `ast.IsNot`.

        This `class` is associated with Python keywords `is not`.
        It is a subclass of `ast.cmpop`.

        It has no AST fields.
        """
        return isinstance(node, ast.IsNot)

    @call
    class JoinedStr:
        """`Be.JoinedStr`, Joined ***Str***ing, matches `class` `ast.JoinedStr`.

        It is a subclass of `ast.expr`.

        Its AST field is `values : Sequence[ast.expr]`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.JoinedStr]:
            return isinstance(node, ast.JoinedStr)

        @staticmethod
        def valuesIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.JoinedStr]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.JoinedStr]:
                return isinstance(node, ast.JoinedStr) and attributeCondition(node.values)
            return workhorse

    @call
    class keyword:
        """`Be.keyword` matches `class` `ast.keyword`.

        This `class` is associated with Python delimiters '='.
        It is a subclass of `ast.AST`.

        Its AST fields are
        - `arg : str | None`
        - `value : ast.expr`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.keyword]:
            return isinstance(node, ast.keyword)

        @staticmethod
        def argIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.keyword]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.keyword]:
                return isinstance(node, ast.keyword) and attributeCondition(node.arg)
            return workhorse

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.keyword]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.keyword]:
                return isinstance(node, ast.keyword) and attributeCondition(node.value)
            return workhorse

    @call
    class Lambda:
        """`Be.Lambda`, Lambda function, matches `class` `ast.Lambda`.

        This `class` is associated with Python keywords `lambda` and Python delimiters ':'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `args : ast.arguments`
        - `body : ast.expr`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Lambda]:
            return isinstance(node, ast.Lambda)

        @staticmethod
        def argsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Lambda]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Lambda]:
                return isinstance(node, ast.Lambda) and attributeCondition(node.args)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Lambda]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Lambda]:
                return isinstance(node, ast.Lambda) and attributeCondition(node.body)
            return workhorse

    @call
    class List:
        """`Be.List` matches `class` `ast.List`.

        This `class` is associated with Python delimiters '[]'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `elts : Sequence[ast.expr]`
        - `ctx : ast.expr_context`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.List]:
            return isinstance(node, ast.List)

        @staticmethod
        def eltsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.List]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.List]:
                return isinstance(node, ast.List) and attributeCondition(node.elts)
            return workhorse

        @staticmethod
        def ctxIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.List]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.List]:
                return isinstance(node, ast.List) and attributeCondition(node.ctx)
            return workhorse

    @call
    class ListComp:
        """`Be.ListComp`, List ***c***o***mp***rehension, matches `class` `ast.ListComp`.

        This `class` is associated with Python delimiters '[]'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `elt : ast.expr`
        - `generators : list[ast.comprehension]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.ListComp]:
            return isinstance(node, ast.ListComp)

        @staticmethod
        def eltIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ListComp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ListComp]:
                return isinstance(node, ast.ListComp) and attributeCondition(node.elt)
            return workhorse

        @staticmethod
        def generatorsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ListComp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ListComp]:
                return isinstance(node, ast.ListComp) and attributeCondition(node.generators)
            return workhorse

    @staticmethod
    def Load(node: ast.AST) -> TypeIs[ast.Load]:
        """`Be.Load` matches `class` `ast.Load`.

        It is a subclass of `ast.expr_context`.

        It has no AST fields.
        """
        return isinstance(node, ast.Load)

    @staticmethod
    def LShift(node: ast.AST) -> TypeIs[ast.LShift]:
        """`Be.LShift`, ***L***eft Shift, matches `class` `ast.LShift`.

        This `class` is associated with Python delimiters '<<=' and Python operators '<<'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.LShift)

    @staticmethod
    def Lt(node: ast.AST) -> TypeIs[ast.Lt]:
        """`Be.Lt`, is ***L***ess ***t***han, matches `class` `ast.Lt`.

        This `class` is associated with Python operators '<'.
        It is a subclass of `ast.cmpop`.

        It has no AST fields.
        """
        return isinstance(node, ast.Lt)

    @staticmethod
    def LtE(node: ast.AST) -> TypeIs[ast.LtE]:
        """`Be.LtE`, is ***L***ess ***t***han or ***E***qual to, matches `class` `ast.LtE`.

        This `class` is associated with Python operators '<='.
        It is a subclass of `ast.cmpop`.

        It has no AST fields.
        """
        return isinstance(node, ast.LtE)

    @call
    class Match:
        """`Be.Match`, Match this, matches `class` `ast.Match`.

        This `class` is associated with Python delimiters ':'.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `subject : ast.expr`
        - `cases : list[ast.match_case]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Match]:
            return isinstance(node, ast.Match)

        @staticmethod
        def subjectIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Match]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Match]:
                return isinstance(node, ast.Match) and attributeCondition(node.subject)
            return workhorse

        @staticmethod
        def casesIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Match]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Match]:
                return isinstance(node, ast.Match) and attributeCondition(node.cases)
            return workhorse

    @call
    class match_case:
        """`Be.match_case`, match case, matches `class` `ast.match_case`.

        This `class` is associated with Python delimiters ':'.
        It is a subclass of `ast.AST`.

        Its AST fields are
        - `pattern : ast.pattern`
        - `guard : ast.expr | None`
        - `body : Sequence[ast.stmt]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.match_case]:
            return isinstance(node, ast.match_case)

        @staticmethod
        def patternIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.match_case]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.match_case]:
                return isinstance(node, ast.match_case) and attributeCondition(node.pattern)
            return workhorse

        @staticmethod
        def guardIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.match_case]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.match_case]:
                return isinstance(node, ast.match_case) and attributeCondition(node.guard)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.match_case]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.match_case]:
                return isinstance(node, ast.match_case) and attributeCondition(node.body)
            return workhorse

    @call
    class MatchAs:
        """`Be.MatchAs`, Match As, matches `class` `ast.MatchAs`.

        This `class` is associated with Python delimiters ':'.
        It is a subclass of `ast.pattern`.

        Its AST fields are
        - `pattern : ast.pattern | None`
        - `name : str | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.MatchAs]:
            return isinstance(node, ast.MatchAs)

        @staticmethod
        def patternIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchAs]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchAs]:
                return isinstance(node, ast.MatchAs) and attributeCondition(node.pattern)
            return workhorse

        @staticmethod
        def nameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchAs]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchAs]:
                return isinstance(node, ast.MatchAs) and attributeCondition(node.name)
            return workhorse

    @call
    class MatchClass:
        """`Be.MatchClass`, Match Class, matches `class` `ast.MatchClass`.

        This `class` is associated with Python delimiters ':'.
        It is a subclass of `ast.pattern`.

        Its AST fields are
        - `cls : ast.expr`
        - `patterns : Sequence[ast.pattern]`
        - `kwd_attrs : list[str]`
        - `kwd_patterns : Sequence[ast.pattern]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.MatchClass]:
            return isinstance(node, ast.MatchClass)

        @staticmethod
        def clsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchClass]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchClass]:
                return isinstance(node, ast.MatchClass) and attributeCondition(node.cls)
            return workhorse

        @staticmethod
        def patternsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchClass]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchClass]:
                return isinstance(node, ast.MatchClass) and attributeCondition(node.patterns)
            return workhorse

        @staticmethod
        def kwd_attrsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchClass]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchClass]:
                return isinstance(node, ast.MatchClass) and attributeCondition(node.kwd_attrs)
            return workhorse

        @staticmethod
        def kwd_patternsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchClass]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchClass]:
                return isinstance(node, ast.MatchClass) and attributeCondition(node.kwd_patterns)
            return workhorse

    @call
    class MatchMapping:
        """`Be.MatchMapping`, Match Mapping, matches `class` `ast.MatchMapping`.

        This `class` is associated with Python delimiters ':'.
        It is a subclass of `ast.pattern`.

        Its AST fields are
        - `keys : Sequence[ast.expr]`
        - `patterns : Sequence[ast.pattern]`
        - `rest : str | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.MatchMapping]:
            return isinstance(node, ast.MatchMapping)

        @staticmethod
        def keysIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchMapping]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchMapping]:
                return isinstance(node, ast.MatchMapping) and attributeCondition(node.keys)
            return workhorse

        @staticmethod
        def patternsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchMapping]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchMapping]:
                return isinstance(node, ast.MatchMapping) and attributeCondition(node.patterns)
            return workhorse

        @staticmethod
        def restIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchMapping]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchMapping]:
                return isinstance(node, ast.MatchMapping) and attributeCondition(node.rest)
            return workhorse

    @call
    class MatchOr:
        """`Be.MatchOr`, Match this Or that, matches `class` `ast.MatchOr`.

        This `class` is associated with Python delimiters ':' and Python operators '|'.
        It is a subclass of `ast.pattern`.

        Its AST field is `patterns : Sequence[ast.pattern]`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.MatchOr]:
            return isinstance(node, ast.MatchOr)

        @staticmethod
        def patternsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchOr]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchOr]:
                return isinstance(node, ast.MatchOr) and attributeCondition(node.patterns)
            return workhorse

    @call
    class MatchSequence:
        """`Be.MatchSequence`, Match this Sequence, matches `class` `ast.MatchSequence`.

        This `class` is associated with Python delimiters ':'.
        It is a subclass of `ast.pattern`.

        Its AST field is `patterns : Sequence[ast.pattern]`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.MatchSequence]:
            return isinstance(node, ast.MatchSequence)

        @staticmethod
        def patternsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchSequence]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchSequence]:
                return isinstance(node, ast.MatchSequence) and attributeCondition(node.patterns)
            return workhorse

    @call
    class MatchSingleton:
        """`Be.MatchSingleton`, Match Singleton, matches `class` `ast.MatchSingleton`.

        This `class` is associated with Python delimiters ':'.
        It is a subclass of `ast.pattern`.

        Its AST field is `value : bool | None`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.MatchSingleton]:
            return isinstance(node, ast.MatchSingleton)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchSingleton]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchSingleton]:
                return isinstance(node, ast.MatchSingleton) and attributeCondition(node.value)
            return workhorse

    @call
    class MatchStar:
        """`Be.MatchStar`, Match Star, matches `class` `ast.MatchStar`.

        This `class` is associated with Python delimiters ':' and Python operators '*'.
        It is a subclass of `ast.pattern`.

        Its AST field is `name : str | None`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.MatchStar]:
            return isinstance(node, ast.MatchStar)

        @staticmethod
        def nameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchStar]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchStar]:
                return isinstance(node, ast.MatchStar) and attributeCondition(node.name)
            return workhorse

    @call
    class MatchValue:
        """`Be.MatchValue`, Match Value, matches `class` `ast.MatchValue`.

        This `class` is associated with Python delimiters ':'.
        It is a subclass of `ast.pattern`.

        Its AST field is `value : ast.expr`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.MatchValue]:
            return isinstance(node, ast.MatchValue)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.MatchValue]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.MatchValue]:
                return isinstance(node, ast.MatchValue) and attributeCondition(node.value)
            return workhorse

    @staticmethod
    def MatMult(node: ast.AST) -> TypeIs[ast.MatMult]:
        """`Be.MatMult`, ***Mat***rix ***Mult***iplication, matches `class` `ast.MatMult`.

        This `class` is associated with Python delimiters '@=' and Python operators '@'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.MatMult)

    @staticmethod
    def Mod(node: ast.AST) -> TypeIs[ast.Mod]:
        """`Be.Mod`, ***Mod***ulo, matches `class` `ast.Mod`.

        This `class` is associated with Python delimiters '%=' and Python operators '%'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.Mod)

    @staticmethod
    def mod(node: ast.AST) -> TypeIs[ast.mod]:
        """`Be.mod`, ***mod***ule, matches any of `class` `ast.mod` | `ast.Expression` | `ast.FunctionType` | `ast.Interactive` | `ast.Module` | `ast.Suite`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.mod)

    @call
    class Module:
        """`Be.Module` matches `class` `ast.Module`.

        It is a subclass of `ast.mod`.

        Its AST fields are
        - `body : Sequence[ast.stmt]`
        - `type_ignores : list[ast.TypeIgnore]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Module]:
            return isinstance(node, ast.Module)

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Module]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Module]:
                return isinstance(node, ast.Module) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def type_ignoresIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Module]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Module]:
                return isinstance(node, ast.Module) and attributeCondition(node.type_ignores)
            return workhorse

    @staticmethod
    def Mult(node: ast.AST) -> TypeIs[ast.Mult]:
        """`Be.Mult`, ***Mult***iplication, matches `class` `ast.Mult`.

        This `class` is associated with Python delimiters '*=' and Python operators '*'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.Mult)

    @call
    class Name:
        """`Be.Name` matches `class` `ast.Name`.

        It is a subclass of `ast.expr`.

        Its AST fields are
        - `id : str`
        - `ctx : ast.expr_context`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Name]:
            return isinstance(node, ast.Name)

        @staticmethod
        def idIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Name]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Name]:
                return isinstance(node, ast.Name) and attributeCondition(node.id)
            return workhorse

        @staticmethod
        def ctxIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Name]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Name]:
                return isinstance(node, ast.Name) and attributeCondition(node.ctx)
            return workhorse

    @call
    class NamedExpr:
        """`Be.NamedExpr`, Named ***Expr***ession, matches `class` `ast.NamedExpr`.

        This `class` is associated with Python operators ':='.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `target : ast.Name`
        - `value : ast.expr`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.NamedExpr]:
            return isinstance(node, ast.NamedExpr)

        @staticmethod
        def targetIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.NamedExpr]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.NamedExpr]:
                return isinstance(node, ast.NamedExpr) and attributeCondition(node.target)
            return workhorse

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.NamedExpr]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.NamedExpr]:
                return isinstance(node, ast.NamedExpr) and attributeCondition(node.value)
            return workhorse

    @call
    class Nonlocal:
        """`Be.Nonlocal` matches `class` `ast.Nonlocal`.

        This `class` is associated with Python keywords `nonlocal`.
        It is a subclass of `ast.stmt`.

        Its AST field is `names : list[str]`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Nonlocal]:
            return isinstance(node, ast.Nonlocal)

        @staticmethod
        def namesIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Nonlocal]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Nonlocal]:
                return isinstance(node, ast.Nonlocal) and attributeCondition(node.names)
            return workhorse

    @staticmethod
    def Not(node: ast.AST) -> TypeIs[ast.Not]:
        """`Be.Not` matches `class` `ast.Not`.

        This `class` is associated with Python keywords `not`.
        It is a subclass of `ast.unaryop`.

        It has no AST fields.
        """
        return isinstance(node, ast.Not)

    @staticmethod
    def NotEq(node: ast.AST) -> TypeIs[ast.NotEq]:
        """`Be.NotEq`, is Not ***Eq***ual to, matches `class` `ast.NotEq`.

        This `class` is associated with Python operators '!='.
        It is a subclass of `ast.cmpop`.

        It has no AST fields.
        """
        return isinstance(node, ast.NotEq)

    @staticmethod
    def NotIn(node: ast.AST) -> TypeIs[ast.NotIn]:
        """`Be.NotIn`, is Not ***In***cluded in or does Not have membership In, matches `class` `ast.NotIn`.

        This `class` is associated with Python keywords `not in`.
        It is a subclass of `ast.cmpop`.

        It has no AST fields.
        """
        return isinstance(node, ast.NotIn)

    @staticmethod
    def operator(node: ast.AST) -> TypeIs[ast.operator]:
        """`Be.operator` matches any of `class` `ast.operator` | `ast.Add` | `ast.BitAnd` | `ast.BitOr` | `ast.BitXor` | `ast.Div` | `ast.FloorDiv` | `ast.LShift` | `ast.MatMult` | `ast.Mod` | `ast.Mult` | `ast.Pow` | `ast.RShift` | `ast.Sub`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.operator)

    @staticmethod
    def Or(node: ast.AST) -> TypeIs[ast.Or]:
        """`Be.Or` matches `class` `ast.Or`.

        This `class` is associated with Python keywords `or`.
        It is a subclass of `ast.boolop`.

        It has no AST fields.
        """
        return isinstance(node, ast.Or)

    @call
    class ParamSpec:
        """`Be.ParamSpec`, ***Param***eter ***Spec***ification, matches `class` `ast.ParamSpec`.

        This `class` is associated with Python delimiters '[]'.
        It is a subclass of `ast.type_param`.

        Its AST fields are
        - `name : str`
        - `default_value : ast.expr | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.ParamSpec]:
            return isinstance(node, ast.ParamSpec)

        @staticmethod
        def nameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ParamSpec]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ParamSpec]:
                return isinstance(node, ast.ParamSpec) and attributeCondition(node.name)
            return workhorse

        @staticmethod
        def default_valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.ParamSpec]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.ParamSpec]:
                return isinstance(node, ast.ParamSpec) and attributeCondition(node.default_value)
            return workhorse

    @staticmethod
    def Pass(node: ast.AST) -> TypeIs[ast.Pass]:
        """`Be.Pass` matches `class` `ast.Pass`.

        This `class` is associated with Python keywords `pass`.
        It is a subclass of `ast.stmt`.

        It has no AST fields.
        """
        return isinstance(node, ast.Pass)

    @staticmethod
    def pattern(node: ast.AST) -> TypeIs[ast.pattern]:
        """`Be.pattern` matches any of `class` `ast.pattern` | `ast.MatchAs` | `ast.MatchClass` | `ast.MatchMapping` | `ast.MatchOr` | `ast.MatchSequence` | `ast.MatchSingleton` | `ast.MatchStar` | `ast.MatchValue`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.pattern)

    @staticmethod
    def Pow(node: ast.AST) -> TypeIs[ast.Pow]:
        """`Be.Pow`, ***Pow***er, matches `class` `ast.Pow`.

        This `class` is associated with Python delimiters '**=' and Python operators '**'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.Pow)

    @call
    class Raise:
        """`Be.Raise` matches `class` `ast.Raise`.

        This `class` is associated with Python keywords `raise`.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `exc : ast.expr | None`
        - `cause : ast.expr | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Raise]:
            return isinstance(node, ast.Raise)

        @staticmethod
        def excIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Raise]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Raise]:
                return isinstance(node, ast.Raise) and attributeCondition(node.exc)
            return workhorse

        @staticmethod
        def causeIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Raise]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Raise]:
                return isinstance(node, ast.Raise) and attributeCondition(node.cause)
            return workhorse

    @call
    class Return:
        """`Be.Return` matches `class` `ast.Return`.

        This `class` is associated with Python keywords `return`.
        It is a subclass of `ast.stmt`.

        Its AST field is `value : ast.expr | None`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Return]:
            return isinstance(node, ast.Return)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Return]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Return]:
                return isinstance(node, ast.Return) and attributeCondition(node.value)
            return workhorse

    @staticmethod
    def RShift(node: ast.AST) -> TypeIs[ast.RShift]:
        """`Be.RShift`, ***R***ight Shift, matches `class` `ast.RShift`.

        This `class` is associated with Python delimiters '>>=' and Python operators '>>'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.RShift)

    @call
    class Set:
        """`Be.Set` matches `class` `ast.Set`.

        This `class` is associated with Python delimiters '{}'.
        It is a subclass of `ast.expr`.

        Its AST field is `elts : Sequence[ast.expr]`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Set]:
            return isinstance(node, ast.Set)

        @staticmethod
        def eltsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Set]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Set]:
                return isinstance(node, ast.Set) and attributeCondition(node.elts)
            return workhorse

    @call
    class SetComp:
        """`Be.SetComp`, Set ***c***o***mp***rehension, matches `class` `ast.SetComp`.

        This `class` is associated with Python delimiters '{}'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `elt : ast.expr`
        - `generators : list[ast.comprehension]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.SetComp]:
            return isinstance(node, ast.SetComp)

        @staticmethod
        def eltIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.SetComp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.SetComp]:
                return isinstance(node, ast.SetComp) and attributeCondition(node.elt)
            return workhorse

        @staticmethod
        def generatorsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.SetComp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.SetComp]:
                return isinstance(node, ast.SetComp) and attributeCondition(node.generators)
            return workhorse

    @call
    class Slice:
        """`Be.Slice` matches `class` `ast.Slice`.

        This `class` is associated with Python delimiters '[], :'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `lower : ast.expr | None`
        - `upper : ast.expr | None`
        - `step : ast.expr | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Slice]:
            return isinstance(node, ast.Slice)

        @staticmethod
        def lowerIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Slice]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Slice]:
                return isinstance(node, ast.Slice) and attributeCondition(node.lower)
            return workhorse

        @staticmethod
        def upperIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Slice]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Slice]:
                return isinstance(node, ast.Slice) and attributeCondition(node.upper)
            return workhorse

        @staticmethod
        def stepIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Slice]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Slice]:
                return isinstance(node, ast.Slice) and attributeCondition(node.step)
            return workhorse

    @call
    class Starred:
        """`Be.Starred` matches `class` `ast.Starred`.

        This `class` is associated with Python operators '*'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `value : ast.expr`
        - `ctx : ast.expr_context`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Starred]:
            return isinstance(node, ast.Starred)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Starred]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Starred]:
                return isinstance(node, ast.Starred) and attributeCondition(node.value)
            return workhorse

        @staticmethod
        def ctxIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Starred]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Starred]:
                return isinstance(node, ast.Starred) and attributeCondition(node.ctx)
            return workhorse

    @staticmethod
    def stmt(node: ast.AST) -> TypeIs[ast.stmt]:
        """`Be.stmt`, ***st***ate***m***en***t***, matches any of `class` `ast.stmt` | `ast.AnnAssign` | `ast.Assert` | `ast.Assign` | `ast.AsyncFor` | `ast.AsyncFunctionDef` | `ast.AsyncWith` | `ast.AugAssign` | `ast.Break` | `ast.ClassDef` | `ast.Continue` | `ast.Delete` | `ast.Expr` | `ast.For` | `ast.FunctionDef` | `ast.Global` | `ast.If` | `ast.Import` | `ast.ImportFrom` | `ast.Match` | `ast.Nonlocal` | `ast.Pass` | `ast.Raise` | `ast.Return` | `ast.Try` | `ast.TryStar` | `ast.TypeAlias` | `ast.While` | `ast.With`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.stmt)

    @staticmethod
    def Store(node: ast.AST) -> TypeIs[ast.Store]:
        """`Be.Store` matches `class` `ast.Store`.

        It is a subclass of `ast.expr_context`.

        It has no AST fields.
        """
        return isinstance(node, ast.Store)

    @staticmethod
    def Sub(node: ast.AST) -> TypeIs[ast.Sub]:
        """`Be.Sub`, ***Sub***traction, matches `class` `ast.Sub`.

        This `class` is associated with Python delimiters '-=' and Python operators '-'.
        It is a subclass of `ast.operator`.

        It has no AST fields.
        """
        return isinstance(node, ast.Sub)

    @call
    class Subscript:
        """`Be.Subscript` matches `class` `ast.Subscript`.

        This `class` is associated with Python delimiters '[]'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `value : ast.expr`
        - `slice : ast.expr`
        - `ctx : ast.expr_context`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Subscript]:
            return isinstance(node, ast.Subscript)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Subscript]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Subscript]:
                return isinstance(node, ast.Subscript) and attributeCondition(node.value)
            return workhorse

        @staticmethod
        def sliceIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Subscript]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Subscript]:
                return isinstance(node, ast.Subscript) and attributeCondition(node.slice)
            return workhorse

        @staticmethod
        def ctxIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Subscript]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Subscript]:
                return isinstance(node, ast.Subscript) and attributeCondition(node.ctx)
            return workhorse

    @call
    class TemplateStr:
        """`Be.TemplateStr`, Template ***Str***ing, matches `class` `ast.TemplateStr`.

        It is a subclass of `ast.expr`.

        Its AST field is `values : Sequence[ast.expr]`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.TemplateStr]:
            return isinstance(node, ast.TemplateStr)

        @staticmethod
        def valuesIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TemplateStr]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TemplateStr]:
                return isinstance(node, ast.TemplateStr) and attributeCondition(node.values)
            return workhorse

    @call
    class Try:
        """`Be.Try` matches `class` `ast.Try`.

        This `class` is associated with Python keywords `try`, `except` and Python delimiters ':'.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `body : Sequence[ast.stmt]`
        - `handlers : list[ast.ExceptHandler]`
        - `orelse : Sequence[ast.stmt]`
        - `finalbody : Sequence[ast.stmt]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Try]:
            return isinstance(node, ast.Try)

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Try]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Try]:
                return isinstance(node, ast.Try) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def handlersIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Try]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Try]:
                return isinstance(node, ast.Try) and attributeCondition(node.handlers)
            return workhorse

        @staticmethod
        def orelseIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Try]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Try]:
                return isinstance(node, ast.Try) and attributeCondition(node.orelse)
            return workhorse

        @staticmethod
        def finalbodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Try]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Try]:
                return isinstance(node, ast.Try) and attributeCondition(node.finalbody)
            return workhorse

    @call
    class TryStar:
        """`Be.TryStar`, Try executing this, protected by `except*` ("except star"), matches `class` `ast.TryStar`.

        This `class` is associated with Python keywords `try`, `except*` and Python delimiters ':'.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `body : Sequence[ast.stmt]`
        - `handlers : list[ast.ExceptHandler]`
        - `orelse : Sequence[ast.stmt]`
        - `finalbody : Sequence[ast.stmt]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.TryStar]:
            return isinstance(node, ast.TryStar)

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TryStar]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TryStar]:
                return isinstance(node, ast.TryStar) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def handlersIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TryStar]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TryStar]:
                return isinstance(node, ast.TryStar) and attributeCondition(node.handlers)
            return workhorse

        @staticmethod
        def orelseIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TryStar]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TryStar]:
                return isinstance(node, ast.TryStar) and attributeCondition(node.orelse)
            return workhorse

        @staticmethod
        def finalbodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TryStar]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TryStar]:
                return isinstance(node, ast.TryStar) and attributeCondition(node.finalbody)
            return workhorse

    @call
    class Tuple:
        """`Be.Tuple` matches `class` `ast.Tuple`.

        This `class` is associated with Python delimiters '()'.
        It is a subclass of `ast.expr`.

        Its AST fields are
        - `elts : Sequence[ast.expr]`
        - `ctx : ast.expr_context`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Tuple]:
            return isinstance(node, ast.Tuple)

        @staticmethod
        def eltsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Tuple]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Tuple]:
                return isinstance(node, ast.Tuple) and attributeCondition(node.elts)
            return workhorse

        @staticmethod
        def ctxIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Tuple]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Tuple]:
                return isinstance(node, ast.Tuple) and attributeCondition(node.ctx)
            return workhorse

    @staticmethod
    def type_ignore(node: ast.AST) -> TypeIs[ast.type_ignore]:
        """`Be.type_ignore`, this `type` error, you ignore it, matches any of `class` `ast.type_ignore` | `ast.TypeIgnore`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.type_ignore)

    @staticmethod
    def type_param(node: ast.AST) -> TypeIs[ast.type_param]:
        """`Be.type_param`, type ***param***eter, matches any of `class` `ast.type_param` | `ast.ParamSpec` | `ast.TypeVar` | `ast.TypeVarTuple`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.type_param)

    @call
    class TypeAlias:
        """`Be.TypeAlias`, Type Alias, matches `class` `ast.TypeAlias`.

        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `name : ast.Name`
        - `type_params : Sequence[ast.type_param]`
        - `value : ast.expr`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.TypeAlias]:
            return isinstance(node, ast.TypeAlias)

        @staticmethod
        def nameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TypeAlias]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TypeAlias]:
                return isinstance(node, ast.TypeAlias) and attributeCondition(node.name)
            return workhorse

        @staticmethod
        def type_paramsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TypeAlias]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TypeAlias]:
                return isinstance(node, ast.TypeAlias) and attributeCondition(node.type_params)
            return workhorse

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TypeAlias]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TypeAlias]:
                return isinstance(node, ast.TypeAlias) and attributeCondition(node.value)
            return workhorse

    @call
    class TypeIgnore:
        """`Be.TypeIgnore`, this Type (`type`) error, Ignore it, matches `class` `ast.TypeIgnore`.

        This `class` is associated with Python delimiters ':'.
        It is a subclass of `ast.type_ignore`.

        Its AST fields are
        - `lineno : int`
        - `tag : str`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.TypeIgnore]:
            return isinstance(node, ast.TypeIgnore)

        @staticmethod
        def linenoIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TypeIgnore]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TypeIgnore]:
                return isinstance(node, ast.TypeIgnore) and attributeCondition(node.lineno)
            return workhorse

        @staticmethod
        def tagIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TypeIgnore]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TypeIgnore]:
                return isinstance(node, ast.TypeIgnore) and attributeCondition(node.tag)
            return workhorse

    @call
    class TypeVar:
        """`Be.TypeVar`, Type ***Var***iable, matches `class` `ast.TypeVar`.

        It is a subclass of `ast.type_param`.

        Its AST fields are
        - `name : str`
        - `bound : ast.expr | None`
        - `default_value : ast.expr | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.TypeVar]:
            return isinstance(node, ast.TypeVar)

        @staticmethod
        def nameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TypeVar]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TypeVar]:
                return isinstance(node, ast.TypeVar) and attributeCondition(node.name)
            return workhorse

        @staticmethod
        def boundIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TypeVar]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TypeVar]:
                return isinstance(node, ast.TypeVar) and attributeCondition(node.bound)
            return workhorse

        @staticmethod
        def default_valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TypeVar]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TypeVar]:
                return isinstance(node, ast.TypeVar) and attributeCondition(node.default_value)
            return workhorse

    @call
    class TypeVarTuple:
        """`Be.TypeVarTuple`, Type ***Var***iable ***Tuple***, matches `class` `ast.TypeVarTuple`.

        This `class` is associated with Python operators '*'.
        It is a subclass of `ast.type_param`.

        Its AST fields are
        - `name : str`
        - `default_value : ast.expr | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.TypeVarTuple]:
            return isinstance(node, ast.TypeVarTuple)

        @staticmethod
        def nameIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TypeVarTuple]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TypeVarTuple]:
                return isinstance(node, ast.TypeVarTuple) and attributeCondition(node.name)
            return workhorse

        @staticmethod
        def default_valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.TypeVarTuple]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.TypeVarTuple]:
                return isinstance(node, ast.TypeVarTuple) and attributeCondition(node.default_value)
            return workhorse

    @staticmethod
    def UAdd(node: ast.AST) -> TypeIs[ast.UAdd]:
        """`Be.UAdd`, ***U***nary ***Add***ition, matches `class` `ast.UAdd`.

        This `class` is associated with Python operators '+'.
        It is a subclass of `ast.unaryop`.

        It has no AST fields.
        """
        return isinstance(node, ast.UAdd)

    @call
    class UnaryOp:
        """`Be.UnaryOp`, ***Un***ary ***Op***eration, matches `class` `ast.UnaryOp`.

        It is a subclass of `ast.expr`.

        Its AST fields are
        - `op : ast.unaryop`
        - `operand : ast.expr`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.UnaryOp]:
            return isinstance(node, ast.UnaryOp)

        @staticmethod
        def opIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.UnaryOp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.UnaryOp]:
                return isinstance(node, ast.UnaryOp) and attributeCondition(node.op)
            return workhorse

        @staticmethod
        def operandIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.UnaryOp]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.UnaryOp]:
                return isinstance(node, ast.UnaryOp) and attributeCondition(node.operand)
            return workhorse

    @staticmethod
    def unaryop(node: ast.AST) -> TypeIs[ast.unaryop]:
        """`Be.unaryop`, ***un***ary ***op***erator, matches any of `class` `ast.unaryop` | `ast.Invert` | `ast.Not` | `ast.UAdd` | `ast.USub`.

        It is a subclass of `ast.AST`.

        It has no AST fields.
        """
        return isinstance(node, ast.unaryop)

    @staticmethod
    def USub(node: ast.AST) -> TypeIs[ast.USub]:
        """`Be.USub`, ***U***nary ***Sub***traction, matches `class` `ast.USub`.

        This `class` is associated with Python operators '-'.
        It is a subclass of `ast.unaryop`.

        It has no AST fields.
        """
        return isinstance(node, ast.USub)

    @call
    class While:
        """`Be.While` matches `class` `ast.While`.

        This `class` is associated with Python keywords `while`.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `test : ast.expr`
        - `body : Sequence[ast.stmt]`
        - `orelse : Sequence[ast.stmt]`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.While]:
            return isinstance(node, ast.While)

        @staticmethod
        def testIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.While]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.While]:
                return isinstance(node, ast.While) and attributeCondition(node.test)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.While]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.While]:
                return isinstance(node, ast.While) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def orelseIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.While]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.While]:
                return isinstance(node, ast.While) and attributeCondition(node.orelse)
            return workhorse

    @call
    class With:
        """`Be.With` matches `class` `ast.With`.

        This `class` is associated with Python keywords `with` and Python delimiters ':'.
        It is a subclass of `ast.stmt`.

        Its AST fields are
        - `items : list[ast.withitem]`
        - `body : Sequence[ast.stmt]`
        - `type_comment : str | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.With]:
            return isinstance(node, ast.With)

        @staticmethod
        def itemsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.With]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.With]:
                return isinstance(node, ast.With) and attributeCondition(node.items)
            return workhorse

        @staticmethod
        def bodyIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.With]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.With]:
                return isinstance(node, ast.With) and attributeCondition(node.body)
            return workhorse

        @staticmethod
        def type_commentIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.With]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.With]:
                return isinstance(node, ast.With) and attributeCondition(node.type_comment)
            return workhorse

    @call
    class withitem:
        """`Be.withitem`, with item, matches `class` `ast.withitem`.

        This `class` is associated with Python keywords `as`.
        It is a subclass of `ast.AST`.

        Its AST fields are
        - `context_expr : ast.expr`
        - `optional_vars : ast.expr | None`
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.withitem]:
            return isinstance(node, ast.withitem)

        @staticmethod
        def context_exprIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.withitem]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.withitem]:
                return isinstance(node, ast.withitem) and attributeCondition(node.context_expr)
            return workhorse

        @staticmethod
        def optional_varsIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.withitem]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.withitem]:
                return isinstance(node, ast.withitem) and attributeCondition(node.optional_vars)
            return workhorse

    @call
    class Yield:
        """`Be.Yield`, Yield an element, matches `class` `ast.Yield`.

        This `class` is associated with Python keywords `yield`.
        It is a subclass of `ast.expr`.

        Its AST field is `value : ast.expr | None`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.Yield]:
            return isinstance(node, ast.Yield)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.Yield]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.Yield]:
                return isinstance(node, ast.Yield) and attributeCondition(node.value)
            return workhorse

    @call
    class YieldFrom:
        """`Be.YieldFrom`, Yield an element From, matches `class` `ast.YieldFrom`.

        This `class` is associated with Python keywords `yield from`.
        It is a subclass of `ast.expr`.

        Its AST field is `value : ast.expr`.
        """

        def __call__(self, node: ast.AST) -> TypeIs[ast.YieldFrom]:
            return isinstance(node, ast.YieldFrom)

        @staticmethod
        def valueIs(attributeCondition: Callable[[Any], bool]) -> Callable[[ast.AST], TypeIs[ast.YieldFrom]]:

            def workhorse(node: ast.AST) -> TypeIs[ast.YieldFrom]:
                return isinstance(node, ast.YieldFrom) and attributeCondition(node.value)
            return workhorse
