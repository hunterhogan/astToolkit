"""Antecedent functions for identifying AST node patterns using the antecedent-action pattern.

(AI generated docstring)

This module provides the `IfThis` class, which contains static methods for generating predicates that match specific Python AST
node patterns. These predicates are designed for use with the antecedent-action pattern in the astToolkit package, enabling
type-safe, composable AST analysis and transformation workflows.

"""
from __future__ import annotations

from astToolkit import Be
from typing import overload, TYPE_CHECKING
import ast

if TYPE_CHECKING:
	from collections.abc import Callable
	from typing import Any, TypeGuard, TypeIs

class IfThis:
	"""Composable predicate generators for AST node identification in antecedent-action workflows.

	(AI generated docstring)

	The `IfThis` class provides static methods that return predicate functions for matching Python AST nodes based on type,
	identifier, structure, or value. These predicates are intended for use with the antecedent-action pattern, supporting
	type-safe AST traversal and transformation with the astToolkit package. Each method returns a callable suitable for use with
	`NodeTourist`, `NodeChanger`, or other toolkit components.

	"""

	@overload
	@staticmethod
	def isAllOf[归木: ast.AST](antecedent: Callable[[ast.AST], TypeIs[归木]], /, *predicate: Callable[[ast.AST], bool]) -> Callable[[ast.AST], TypeGuard[归木]]: ...
	@overload
	@staticmethod
	def isAllOf(*predicate: Callable[[ast.AST], bool]) -> Callable[[ast.AST], bool]: ...
	@staticmethod
	def isAllOf(*predicate: Callable[[ast.AST], bool]) -> Callable[[ast.AST], bool]:
		"""Combine predicates that must all match the same AST node.

		(AI generated docstring)

		You can use the combined predicate as `findThis` in `NodeTourist` or `NodeChanger`.
		Each predicate receives the same node, in the supplied order. Evaluation stops at the
		first false result. An empty combination returns `True` for every node.

		Parameters
		----------
		*predicate : Callable[[ast.AST], bool]
			Conditions that must all hold. Put a node-type condition before any condition that
			requires attributes of that type.

		Returns
		-------
		findThis : Callable[[ast.AST], bool]
			Predicate returning `True` when every supplied condition holds. A leading `TypeIs`
			predicate preserves the matched node type for visitor actions through `TypeGuard`.

		See Also
		--------
		`isAnyOf`
			Match a node when at least one condition holds.
		`astToolkit.NodeTourist`
			Read matching nodes, including through nested visitors.
		`astToolkit.NodeChanger`
			Transform matching nodes, including through nested visitors.

		Nested Visitors
		---------------
		As an alternative, give an outer visitor an inner visitor's bound `visit` method as
		`doThat`. The outer predicate selects a node, and the inner visitor applies the next
		condition within that subtree. The inner visitor can also match descendants, so this
		technique differs from testing every condition on the same node. The visitor class
		docstrings explain traversal and result capture in more detail.

		Examples
		--------
		Select assignments of literal values to names, as used in scalar-variable preparation.

			```python
			from astToolkit import Be, IfThis

			findThis = IfThis.isAllOf(
				IfThis.isAssignAndTargets0Is(Be.Name)
				, Be.Assign.valueIs(Be.Constant))
			```
		"""
		def workhorse(node: ast.AST) -> bool:
			return all(antecedent(node) for antecedent in predicate)
		return workhorse

	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST](predicate一: Callable[[ast.AST], TypeIs[归一]], predicate二: Callable[[ast.AST], TypeIs[归二]], /) -> Callable[[ast.AST], TypeIs[归一 | 归二]]: ...
	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST](predicate一: Callable[[ast.AST], TypeIs[归一]], predicate二: Callable[[ast.AST], TypeGuard[归二]], /) -> Callable[[ast.AST], TypeGuard[归一 | 归二]]: ...
	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST](predicate一: Callable[[ast.AST], TypeGuard[归一]], predicate二: Callable[[ast.AST], TypeIs[归二]], /) -> Callable[[ast.AST], TypeGuard[归一 | 归二]]: ...
	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST](predicate一: Callable[[ast.AST], TypeGuard[归一]], predicate二: Callable[[ast.AST], TypeGuard[归二]], /) -> Callable[[ast.AST], TypeGuard[归一 | 归二]]: ...
	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST, 归三: ast.AST](predicate一: Callable[[ast.AST], TypeIs[归一]], predicate二: Callable[[ast.AST], TypeIs[归二]], predicate三: Callable[[ast.AST], TypeIs[归三]], /) -> Callable[[ast.AST], TypeIs[归一 | 归二 | 归三]]: ...
	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST, 归三: ast.AST](predicate一: Callable[[ast.AST], TypeIs[归一]], predicate二: Callable[[ast.AST], TypeIs[归二]], predicate三: Callable[[ast.AST], TypeGuard[归三]], /) -> Callable[[ast.AST], TypeGuard[归一 | 归二 | 归三]]: ...
	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST, 归三: ast.AST](predicate一: Callable[[ast.AST], TypeIs[归一]], predicate二: Callable[[ast.AST], TypeGuard[归二]], predicate三: Callable[[ast.AST], TypeIs[归三]], /) -> Callable[[ast.AST], TypeGuard[归一 | 归二 | 归三]]: ...
	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST, 归三: ast.AST](predicate一: Callable[[ast.AST], TypeIs[归一]], predicate二: Callable[[ast.AST], TypeGuard[归二]], predicate三: Callable[[ast.AST], TypeGuard[归三]], /) -> Callable[[ast.AST], TypeGuard[归一 | 归二 | 归三]]: ...
	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST, 归三: ast.AST](predicate一: Callable[[ast.AST], TypeGuard[归一]], predicate二: Callable[[ast.AST], TypeIs[归二]], predicate三: Callable[[ast.AST], TypeIs[归三]], /) -> Callable[[ast.AST], TypeGuard[归一 | 归二 | 归三]]: ...
	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST, 归三: ast.AST](predicate一: Callable[[ast.AST], TypeGuard[归一]], predicate二: Callable[[ast.AST], TypeIs[归二]], predicate三: Callable[[ast.AST], TypeGuard[归三]], /) -> Callable[[ast.AST], TypeGuard[归一 | 归二 | 归三]]: ...
	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST, 归三: ast.AST](predicate一: Callable[[ast.AST], TypeGuard[归一]], predicate二: Callable[[ast.AST], TypeGuard[归二]], predicate三: Callable[[ast.AST], TypeIs[归三]], /) -> Callable[[ast.AST], TypeGuard[归一 | 归二 | 归三]]: ...
	@overload
	@staticmethod
	def isAnyOf[归一: ast.AST, 归二: ast.AST, 归三: ast.AST](predicate一: Callable[[ast.AST], TypeGuard[归一]], predicate二: Callable[[ast.AST], TypeGuard[归二]], predicate三: Callable[[ast.AST], TypeGuard[归三]], /) -> Callable[[ast.AST], TypeGuard[归一 | 归二 | 归三]]: ...
	@overload
	@staticmethod
	def isAnyOf(*predicate: Callable[[ast.AST], bool]) -> Callable[[ast.AST], bool]: ...
	@staticmethod
	def isAnyOf(*predicate: Callable[[ast.AST], bool]) -> Callable[[ast.AST], bool]:
		"""Combine predicates that allow any one match on an AST node.

		(AI generated docstring)

		You can use the combined predicate as `findThis` in `NodeTourist` or `NodeChanger`.
		Each predicate receives the same node, in the supplied order. Evaluation stops at the
		first true result. An empty combination returns `False` for every node.

		Parameters
		----------
		*predicate : Callable[[ast.AST], bool]
			Alternative conditions. Each condition must accept any AST node because a false
			result from an earlier condition does not establish the node's type.

		Returns
		-------
		findThis : Callable[[ast.AST], bool]
			Predicate returning `True` when at least one supplied condition holds. For two or three
			conditions, `TypeIs` predicates combine into a `TypeIs` predicate for the union of their
			node types, and a mixture of `TypeIs` and `TypeGuard` predicates combines into a `TypeGuard`
			predicate for that union.

		See Also
		--------
		`isAllOf`
			Match a node only when every condition holds.

		Examples
		--------
		Select both forms of import statement when rebuilding a module's import ledger.

			```python
			from astToolkit import Be, IfThis, NodeChanger, Then

			removeImports = NodeChanger(
				IfThis.isAnyOf(Be.ImportFrom, Be.Import), Then.removeIt)
			```
		"""
		def workhorse(node: ast.AST) -> bool:
			return any(antecedent(node) for antecedent in predicate)
		return workhorse

	@staticmethod
	def is_argIdentifier(identifier: str) -> Callable[[ast.AST], TypeIs[ast.arg]]:
		"""Return a predicate matching an `ast.arg` node with a specific identifier.

		(AI generated docstring)

		Parameters
		----------
		identifier : str
			The argument name to match against the `arg` (**arg**ument) field of an `ast.arg` node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.arg]]
			Predicate returning `True` if the node is an `ast.arg` with the given identifier.
		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.arg]:
			return Be.arg.argIs(IfThis.isIdentifier(identifier))(node)
		return workhorse

	@staticmethod
	def is_keywordIdentifier(identifier: str | None) -> Callable[[ast.AST], TypeIs[ast.keyword]]:
		"""Return a predicate matching an `ast.keyword` node with a specific identifier.

		(AI generated docstring)

		Parameters
		----------
		identifier : str | None
			The keyword argument name to match against the `arg` (**arg**ument) field of an `ast.keyword` node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.keyword]]
			Predicate returning `True` if the node is an `ast.keyword` with the given identifier.
		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.keyword]:
			return Be.keyword.argIs(IfThis.isIdentifier(identifier))(node)
		return workhorse

	@staticmethod
	def isAssignAndTargets0Is(targets0Predicate: Callable[[ast.AST], bool]) -> Callable[[ast.AST], TypeIs[ast.Assign]]:
		"""Return a predicate matching an `ast.Assign` node whose first target matches a given predicate.

		(AI generated docstring)

		Parameters
		----------
		targets0Predicate : Callable[[ast.AST], bool]
			Predicate to apply to the first element of the `targets` field of an `ast.Assign` node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.Assign]]
			Predicate returning `True` if the node is an `ast.Assign` and its first target matches `targets0Predicate`.
		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.Assign]:
			return Be.Assign(node) and targets0Predicate(node.targets[0])  # pyrefly: ignore[missing-attribute] https://github.com/pyrefly-org/pyrefly/issues/5809
		return workhorse

	@staticmethod
	def isAttributeIdentifier(identifier: str) -> Callable[[ast.AST], TypeIs[ast.Attribute]]:
		"""Return a predicate matching an `ast.Attribute` node whose value matches a nested identifier.

		(AI generated docstring)

		Parameters
		----------
		identifier : str
			The identifier to match in the value of the `ast.Attribute` node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.Attribute]]
			Predicate returning `True` if the node is an `ast.Attribute` whose value matches the identifier.
		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.Attribute]:
			return Be.Attribute.valueIs(IfThis.isNestedNameIdentifier(identifier))(node)
		return workhorse

	@staticmethod
	def isAttributeName(node: ast.AST) -> TypeIs[ast.Attribute]:
		"""Return `True` if the node is an `ast.Attribute` whose value is an `ast.Name` node.

		(AI generated docstring)

		Parameters
		----------
		node : ast.AST
			The AST node to check.

		Returns
		-------
		result : TypeIs[ast.Attribute]
			`True` if the node is an `ast.Attribute` with a value of type `ast.Name`.
		"""
		return Be.Attribute.valueIs(Be.Name)(node)

	@staticmethod
	def isAttributeNamespaceIdentifier(namespace: str, identifier: str) -> Callable[[ast.AST], TypeIs[ast.Attribute]]:
		"""Return a predicate matching an `ast.Attribute` node with a specific namespace and identifier.

		(AI generated docstring)

		Parameters
		----------
		namespace : str
			The namespace identifier to match in the value's `id` (**id**entifier) field.
		identifier : str
			The attribute identifier to match in the `attr` (**attr**ibute) field.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.Attribute]]
			Predicate returning `True` if the node is an `ast.Attribute` with the given namespace and identifier.
		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.Attribute]:
			return Be.Attribute.valueIs(Be.Name.idIs(IfThis.isIdentifier(namespace)))(node) and Be.Attribute.attrIs(IfThis.isIdentifier(identifier))(node)
		return workhorse

	@staticmethod
	def isCallIdentifier(identifier: str) -> Callable[[ast.AST], TypeIs[ast.Call]]:
		"""Return a predicate matching an `ast.Call` node whose function is a `Name` with a specific identifier.

		(AI generated docstring)

		Parameters
		----------
		identifier : str
			The function name to match in the `id` (**id**entifier) field of the `Name` node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.Call]]
			Predicate returning `True` if the node is an `ast.Call` to the given identifier.
		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.Call]:
			return Be.Call.funcIs(Be.Name.idIs(IfThis.isIdentifier(identifier)))(node)
		return workhorse

	@staticmethod
	def isCallAttributeNamespaceIdentifier(namespace: str, identifier: str) -> Callable[[ast.AST], TypeIs[ast.Call]]:
		"""Return a predicate matching an `ast.Call` node whose function is an `ast.Attribute` with a specific namespace and identifier.

		(AI generated docstring)

		Parameters
		----------
		namespace : str
			The namespace identifier to match in the attribute's value.
		identifier : str
			The attribute identifier to match in the `attr` (**attr**ibute) field.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.Call]]
			Predicate returning `True` if the node is an `ast.Call` whose function is an `ast.Attribute` with the given namespace and identifier.

		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.Call]:
			return Be.Call.funcIs(IfThis.isAttributeNamespaceIdentifier(namespace, identifier))(node)
		return workhorse

	@staticmethod
	def isCallToName(node: ast.AST) -> TypeIs[ast.Call]:
		"""Return `True` if the node is an `ast.Call` whose function is a `Name` node.

		(AI generated docstring)

		Parameters
		----------
		node : ast.AST
			The AST node to check.

		Returns
		-------
		result : TypeIs[ast.Call]
			`True` if the node is an `ast.Call` whose function is a `Name` node.

		"""
		return Be.Call.funcIs(Be.Name)(node)

	@staticmethod
	def isClassDefIdentifier(identifier: str) -> Callable[[ast.AST], TypeIs[ast.ClassDef]]:
		"""Return a predicate matching an `ast.ClassDef` node with a specific identifier.

		(AI generated docstring)

		Parameters
		----------
		identifier : str
			The class name to match in the `name` field of the `ast.ClassDef` node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.ClassDef]]
			Predicate returning `True` if the node is an `ast.ClassDef` with the given identifier.

		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.ClassDef]:
			return Be.ClassDef.nameIs(IfThis.isIdentifier(identifier))(node)
		return workhorse

	@staticmethod
	def isConstant_value(value: Any) -> Callable[[ast.AST], TypeIs[ast.Constant]]:
		"""Return a predicate matching an `ast.Constant` node with a specific value.

		(AI generated docstring)

		Parameters
		----------
		value : Any
			The value to match in the `value` field of the `ast.Constant` node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.Constant]]
			Predicate returning `True` if the node is an `ast.Constant` with the given value.

		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.Constant]:
			return Be.Constant.valueIs(lambda thisAttribute: thisAttribute == value)(node)
		return workhorse

	@staticmethod
	def isFunctionDefIdentifier(identifier: str) -> Callable[[ast.AST], TypeIs[ast.FunctionDef]]:
		"""Return a predicate matching an `ast.FunctionDef` node with a specific identifier.

		(AI generated docstring)

		Parameters
		----------
		identifier : str
			The function name to match in the `name` field of the `ast.FunctionDef` node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.FunctionDef]]
			Predicate returning `True` if the node is an `ast.FunctionDef` with the given identifier.

		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.FunctionDef]:
			return Be.FunctionDef.nameIs(IfThis.isIdentifier(identifier))(node)
		return workhorse

	@staticmethod
	def isIdentifier(identifier: str | None) -> Callable[[str | None], TypeIs[str]]:
		"""Return a predicate matching a string or None value to a specific identifier.

		(AI generated docstring)

		Parameters
		----------
		identifier : str | None
			The identifier to match.

		Returns
		-------
		predicate : Callable[[str | None], TypeIs[str]]
			Predicate returning `True` if the value matches the identifier.

		"""
		def workhorse(node: str | None) -> TypeIs[str]:
			return node == identifier
		return workhorse

	@staticmethod
	def isIfUnaryNotAttributeNamespaceIdentifier(namespace: str, identifier: str) -> Callable[[ast.AST], TypeIs[ast.If]]:
		"""Return a predicate matching an `ast.If` node whose test is a unary NOT of an attribute with a specific namespace and identifier.

		(AI generated docstring)

		Parameters
		----------
		namespace : str
			The namespace identifier to match in the attribute's value.
		identifier : str
			The attribute identifier to match in the `attr` (**attr**ibute) field.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.If]]
			Predicate returning `True` if the node is an `ast.If` whose test is a unary NOT of an attribute with the given namespace and identifier.

		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.If]:
			return Be.If.testIs(IfThis.isUnaryNotAttributeNamespaceIdentifier(namespace, identifier))(node)
		return workhorse

	@staticmethod
	def isNameIdentifier(identifier: str) -> Callable[[ast.AST], TypeIs[ast.Name]]:
		"""Return a predicate matching an `ast.Name` node with a specific identifier.

		(AI generated docstring)

		Parameters
		----------
		identifier : str
			The identifier to match in the `id` (**id**entifier) field of the `ast.Name` node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.Name]]
			Predicate returning `True` if the node is an `ast.Name` with the given identifier.

		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.Name]:
			return Be.Name.idIs(IfThis.isIdentifier(identifier))(node)
		return workhorse

	@staticmethod
	def isNestedNameIdentifier(identifier: str) -> Callable[[ast.AST], TypeIs[ast.Attribute | ast.Starred | ast.Subscript]]:
		"""Return a predicate matching an `ast.Name`, `ast.Attribute`, `ast.Subscript`, or `ast.Starred` node with a specific identifier.

		(AI generated docstring)

		Parameters
		----------
		identifier : str
			The identifier to match in the node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.Attribute | ast.Starred | ast.Subscript]]
			Predicate returning `True` if the node is a `Name`, `Attribute`, `Subscript`, or `Starred` with the given identifier.

		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.Attribute | ast.Starred | ast.Subscript]:
			return IfThis.isNameIdentifier(identifier)(node) or IfThis.isAttributeIdentifier(identifier)(node) or IfThis.isSubscriptIdentifier(identifier)(node) or IfThis.isStarredIdentifier(identifier)(node)
		return workhorse

	@staticmethod
	def isStarredIdentifier(identifier: str) -> Callable[[ast.AST], TypeIs[ast.Starred]]:
		"""Return a predicate matching an `ast.Starred` node whose value matches a specific identifier.

		(AI generated docstring)

		Parameters
		----------
		identifier : str
			The identifier to match in the value of the `ast.Starred` node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.Starred]]
			Predicate returning `True` if the node is an `ast.Starred` whose value matches the identifier.

		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.Starred]:
			return Be.Starred.valueIs(IfThis.isNestedNameIdentifier(identifier))(node)
		return workhorse

	@staticmethod
	def isSubscriptIdentifier(identifier: str) -> Callable[[ast.AST], TypeIs[ast.Subscript]]:
		"""Return a predicate matching an `ast.Subscript` node whose value matches a specific identifier.

		(AI generated docstring)

		Parameters
		----------
		identifier : str
			The identifier to match in the value of the `ast.Subscript` node.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.Subscript]]
			Predicate returning `True` if the node is a `Subscript` whose value matches the identifier.

		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.Subscript]:
			return Be.Subscript.valueIs(IfThis.isNestedNameIdentifier(identifier))(node)
		return workhorse

	@staticmethod
	def isUnaryNotAttributeNamespaceIdentifier(namespace: str, identifier: str) -> Callable[[ast.AST], TypeIs[ast.UnaryOp]]:
		"""Return a predicate matching an `ast.UnaryOp` node representing a NOT operation on an attribute with a specific namespace and identifier.

		(AI generated docstring)

		Parameters
		----------
		namespace : str
			The namespace identifier to match in the attribute's value.
		identifier : str
			The attribute identifier to match in the `attr` (**attr**ibute) field.

		Returns
		-------
		predicate : Callable[[ast.AST], TypeIs[ast.UnaryOp]]
			Predicate returning `True` if the node is a `UnaryOp` representing NOT of an attribute with the given namespace and identifier.

		"""
		def workhorse(node: ast.AST) -> TypeIs[ast.UnaryOp]:
			return (Be.UnaryOp(node)
					and Be.Not(node.op)  # pyrefly: ignore[missing-attribute] https://github.com/pyrefly-org/pyrefly/issues/5809
					and IfThis.isAttributeNamespaceIdentifier(namespace, identifier)(node.operand))  # pyrefly: ignore[missing-attribute] https://github.com/pyrefly-org/pyrefly/issues/5809
		return workhorse

	@staticmethod
	def matchesMeButNotAnyDescendant(predicate: Callable[[ast.AST], bool]) -> Callable[[ast.AST], bool]:
		"""Return a predicate that matches a node if it matches the given predicate, but no descendant matches it.

		(AI generated docstring)

		Parameters
		----------
		predicate : Callable[[ast.AST], bool]
			Predicate to match against the node and its descendants.

		Returns
		-------
		predicate : Callable[[ast.AST], bool]
			Predicate returning `True` if the node matches and no descendant matches.

		"""
		def workhorse(node: ast.AST) -> bool:
			return predicate(node) and IfThis.matchesNoDescendant(predicate)(node)
		return workhorse

	@staticmethod
	def matchesNoDescendant(predicate: Callable[[ast.AST], bool]) -> Callable[[ast.AST], bool]:
		"""Return a predicate that matches a node if no descendant matches the given predicate.

		(AI generated docstring)

		Parameters
		----------
		predicate : Callable[[ast.AST], bool]
			Predicate to check against all descendants of the node.

		Returns
		-------
		predicate : Callable[[ast.AST], bool]
			Predicate returning `True` if no descendant matches the predicate.

		"""
		def workhorse(node: ast.AST) -> bool:
			return all(not (descendant is not node and predicate(descendant)) for descendant in ast.walk(node))
		return workhorse

	@staticmethod
	def unparseIs(astAST: ast.AST) -> Callable[[ast.AST], bool]:
		"""Return a predicate that matches a node if its unparsed code matches the unparsed code of a given AST node.

		(AI generated docstring)

		Parameters
		----------
		astAST : ast.AST
			The AST node to compare against.

		Returns
		-------
		predicate : Callable[[ast.AST], bool]
			Predicate returning `True` if the node's unparsed code matches the given AST node's unparsed code.

		"""
		def workhorse(node: ast.AST) -> bool:
			return ast.unparse(node) == ast.unparse(astAST)
		return workhorse

	@staticmethod
	def astIs[木: ast.AST](astAST: 木) -> Callable[[ast.AST], TypeIs[木]]:
		def workhorse(node: ast.AST) -> TypeIs[木]:
			return ast.compare(node, astAST)
		return workhorse
