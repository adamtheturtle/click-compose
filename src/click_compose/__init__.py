"""Compose Click callbacks to build flexible CLI applications."""

from collections.abc import Callable, Sequence
from typing import Protocol, overload

import click
from beartype import beartype


class ClickCallback[Input, Output](Protocol):
    """A parameter callback that accepts an input and returns a value.

    In a callback chain, the next callback receives the returned value.
    """

    # Vulture reports this method as unused when self is positional-only.
    # https://github.com/jendrikseipp/vulture/pull/444
    def __call__(  # noqa: V103
        self,
        ctx: click.Context | None,
        param: click.Parameter | None,
        value: Input,
        /,
    ) -> Output:
        """Process the parameter value."""
        ...


@beartype
def sequence_validator[T, U](
    *,
    validator: Callable[[click.Context | None, click.Parameter | None, T], U],
) -> Callable[
    [click.Context | None, click.Parameter | None, Sequence[T]],
    Sequence[U],
]:
    """Wrap a single-value validator to apply it to a sequence of values.

    This function takes a Click callback that validates a single value and
    returns a new callback that applies the same validation to each element
    in a sequence. The validator can transform the type of each element.

    Args:
        validator: A Click callback that validates a single value.

    Returns:
        A Click callback that validates a sequence of values.
    """

    def callback(
        ctx: click.Context | None,
        param: click.Parameter | None,
        value: Sequence[T],
        /,
    ) -> Sequence[U]:
        """Apply the validator to each element in the sequence."""
        return_values: list[U] = []
        for item in value:
            returned_value = validator(ctx, param, item)
            return_values.append(returned_value)
        return return_values

    return callback


@beartype
def _deduplicate_sequence[T](*, sequence: Sequence[T]) -> tuple[T, ...]:
    """Return unique sequence items in their original order.

    raises: TypeError
    post[]:
        len(_) <= len(sequence)
        all(item in sequence for item in _)
        all(item in _ for item in sequence)
        all(_.count(item) == 1 for item in _)
        tuple(map(sequence.index, _)) == tuple(sorted(map(sequence.index, _)))
    """
    return tuple(dict.fromkeys(sequence).keys())


@beartype
def deduplicate[T](
    ctx: click.Context | None,
    param: click.Parameter | None,
    sequence: Sequence[T],
    /,
) -> Sequence[T]:
    """
    Return the sequence with duplicates removed while preserving
    order.
    """
    # We "use" the parameters to silence unused-argument tooling.
    del ctx
    del param

    return _deduplicate_sequence(sequence=sequence)


# Finite overloads check each type transition in a callback chain.
# https://github.com/python/mypy/issues/8449
# https://discuss.python.org/t/proposal-feedback-wanted-typing-relatedtypes-typing-relation-enables-type-hinting-variadic-compose-etc/56698
@overload
def multi_callback[T0, T1](
    *,
    callbacks: tuple[ClickCallback[T0, T1],],
) -> ClickCallback[T0, T1]: ...


@overload
def multi_callback[T0, T1, T2](
    *,
    callbacks: tuple[
        ClickCallback[T0, T1],
        ClickCallback[T1, T2],
    ],
) -> ClickCallback[T0, T2]: ...


@overload
def multi_callback[T0, T1, T2, T3](
    *,
    callbacks: tuple[
        ClickCallback[T0, T1],
        ClickCallback[T1, T2],
        ClickCallback[T2, T3],
    ],
) -> ClickCallback[T0, T3]: ...


@overload
def multi_callback[T0, T1, T2, T3, T4](
    *,
    callbacks: tuple[
        ClickCallback[T0, T1],
        ClickCallback[T1, T2],
        ClickCallback[T2, T3],
        ClickCallback[T3, T4],
    ],
) -> ClickCallback[T0, T4]: ...


@overload
def multi_callback[T0, T1, T2, T3, T4, T5](
    *,
    callbacks: tuple[
        ClickCallback[T0, T1],
        ClickCallback[T1, T2],
        ClickCallback[T2, T3],
        ClickCallback[T3, T4],
        ClickCallback[T4, T5],
    ],
) -> ClickCallback[T0, T5]: ...


@overload
def multi_callback[T0, T1, T2, T3, T4, T5, T6](
    *,
    callbacks: tuple[
        ClickCallback[T0, T1],
        ClickCallback[T1, T2],
        ClickCallback[T2, T3],
        ClickCallback[T3, T4],
        ClickCallback[T4, T5],
        ClickCallback[T5, T6],
    ],
) -> ClickCallback[T0, T6]: ...


@overload
def multi_callback[T0, T1, T2, T3, T4, T5, T6, T7](
    *,
    callbacks: tuple[
        ClickCallback[T0, T1],
        ClickCallback[T1, T2],
        ClickCallback[T2, T3],
        ClickCallback[T3, T4],
        ClickCallback[T4, T5],
        ClickCallback[T5, T6],
        ClickCallback[T6, T7],
    ],
) -> ClickCallback[T0, T7]: ...


@overload
def multi_callback[T0, T1, T2, T3, T4, T5, T6, T7, T8](
    *,
    callbacks: tuple[
        ClickCallback[T0, T1],
        ClickCallback[T1, T2],
        ClickCallback[T2, T3],
        ClickCallback[T3, T4],
        ClickCallback[T4, T5],
        ClickCallback[T5, T6],
        ClickCallback[T6, T7],
        ClickCallback[T7, T8],
    ],
) -> ClickCallback[T0, T8]: ...


@overload
def multi_callback[T0, T1, T2, T3, T4, T5, T6, T7, T8, T9](
    *,
    callbacks: tuple[
        ClickCallback[T0, T1],
        ClickCallback[T1, T2],
        ClickCallback[T2, T3],
        ClickCallback[T3, T4],
        ClickCallback[T4, T5],
        ClickCallback[T5, T6],
        ClickCallback[T6, T7],
        ClickCallback[T7, T8],
        ClickCallback[T8, T9],
    ],
) -> ClickCallback[T0, T9]: ...


@overload
def multi_callback[T0, T1, T2, T3, T4, T5, T6, T7, T8, T9, T10](
    *,
    callbacks: tuple[
        ClickCallback[T0, T1],
        ClickCallback[T1, T2],
        ClickCallback[T2, T3],
        ClickCallback[T3, T4],
        ClickCallback[T4, T5],
        ClickCallback[T5, T6],
        ClickCallback[T6, T7],
        ClickCallback[T7, T8],
        ClickCallback[T8, T9],
        ClickCallback[T9, T10],
    ],
) -> ClickCallback[T0, T10]: ...


@overload
def multi_callback[T](
    *,
    callbacks: list[ClickCallback[T, T]],
) -> ClickCallback[T, T]: ...


@beartype
def multi_callback(
    *,
    callbacks: Sequence[Callable[..., object]],
) -> Callable[..., object]:
    """Apply Click callbacks in order.

    Tuple literals of up to ten callbacks preserve intermediate types
    under static type checking. A typed list of callbacks with a shared
    input and output type may have any length. An empty list produces an
    identity callback.

    Args:
        callbacks: The callbacks to apply, in order.

    Returns:
        A Click callback that applies every callback in sequence.
    """

    def callback(
        ctx: click.Context | None,
        param: click.Parameter | None,
        value: object,
        /,
    ) -> object:
        """Apply each callback to the preceding result."""
        for item in callbacks:
            value = item(ctx, param, value)
        return value

    return callback
