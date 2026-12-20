from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import fields, is_dataclass
from functools import reduce
from inspect import Parameter, signature
from typing import Any


class ComputationComposer:
    """
    Evaluates named computations defined by Python expressions and callables.

    Computations execute in definition order, allowing subsequent
    operations to reference previously computed outputs.

    Parameters
    ----------
    formulas : mapping of str to str or callable, optional
        Output variable names mapped to expression strings or callables.
    namespace : mapping of str to object, optional
        Additional variables, functions, modules, and constants
        available during evaluation.
    **expressions : str or callable
        Named computations supplied as keyword arguments.

    Raises
    ------
    TypeError
        If computations are supplied through both formulas
        and keyword arguments.

    Notes
    -----
    Callable parameters are matched by name against input variables,
    namespace entries, and previously computed outputs.

    Input values are not automatically cast. Result types and dtypes
    depend on the underlying operations.

    Callable parameters must support name-based keyword binding.
    Computation dependencies are not automatically reordered
    or checked for cycles.

    Warnings
    --------
    Expression strings must be trusted because eval() can execute
    arbitrary Python code.

    Examples
    --------
    >>> engine = ComputationComposer(
    ...     squared_norm="x**2 + y**2",
    ...     norm=lambda squared_norm: squared_norm**0.5,
    ... )
    >>> engine.compute({"x": 3, "y": 4})
    {'squared_norm': 25, 'norm': 5.0}
    """
    def __init__(
        self,
        formulas: Mapping[str, str | Callable[..., Any]] | None = None,
        *,
        namespace: Mapping[str, Any] | None = None,
        **expressions: str | Callable[..., Any],
    ) -> None:
        if formulas is not None and expressions:
            raise TypeError(
                "Provide formulas as a mapping or keyword arguments."
            )

        self.formulas = dict(
            formulas
            if formulas is not None
            else expressions
        )
        self.namespace = (
            dict(namespace)
            if namespace is not None
            else {}
        )

    def _evaluate(
        self,
        operation: str | Callable[..., Any],
        scope: dict[str, Any],
    ) -> Any:
        context = {**self.namespace, **scope}

        if isinstance(operation, str):
            return eval(operation, context)

        return operation(
            **{
                name: context[name]
                for name, param
                in signature(operation).parameters.items()
                if name in context
                and param.kind in (
                    Parameter.POSITIONAL_OR_KEYWORD,
                    Parameter.KEYWORD_ONLY,
                )
            }
        )

    def compute(
        self,
        data: Any,
        include_input: bool = False,
    ) -> Any:
        """
        Evaluates configured computations against the supplied input data.

        Parameters
        ----------
        data : dict, dataclass, pandas.Series, pandas.DataFrame or polars.DataFrame
            Input variables and their corresponding values.
            Series inputs must be indexed by variable names.
        include_input : bool, default False
            Whether to retain input variables alongside computed outputs.

        Returns
        -------
        dict, pandas.DataFrame or polars.DataFrame
            Computation results. DataFrame inputs retain their original
            backend, while other inputs return a dictionary.

        Notes
        -----
        Computations execute sequentially in definition order.
        Arithmetic, broadcasting, alignment, and output dtypes follow
        the behaviour of the underlying input types and operations.
        """
        variables = reduce(
            lambda scope, name: {
                **scope,
                name: self._evaluate(
                    self.formulas[name], scope
                ),
            },
            self.formulas,
            {
                name: data[name]
                for name in data.columns
            }
            if hasattr(data, "columns")
            else {
                field.name: getattr(data, field.name)
                for field in fields(data)
            }
            if is_dataclass(data) and not isinstance(data, type)
            else dict(data),
        )

        result = {
            name: variables[name]
            for name in self.formulas
        }

        if hasattr(data, "columns"):
            output = (
                data.assign(**result)
                if hasattr(data, "assign")
                else data.with_columns(**result)
            )
            return (
                output
                if include_input
                else output[list(result)]
            )

        return variables if include_input else result
