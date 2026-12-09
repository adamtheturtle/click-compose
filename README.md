# click-compose

[![Build Status](https://github.com/adamtheturtle/click-compose/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/adamtheturtle/click-compose/actions/workflows/ci.yml) [![PyPI](https://badge.fury.io/py/click-compose.svg)](https://badge.fury.io/py/click-compose)

Composable Click callback utilities for building flexible CLI applications.

- [Installation](#installation)
- [Quick Start](#quick-start)
  - [multi_callback](#multi_callback)
  - [sequence_validator](#sequence_validator)
  - [deduplicate](#deduplicate)
- [Documentation](#documentation)

## Installation

```shell
$ pip install click-compose
```

Or with `uv`:

```shell
$ uv add click-compose
```

## Quick Start

`click-compose` provides utilities for composing Click callbacks:

### multi_callback

Compose callbacks into one callback that applies them in sequence.
Use a tuple for type-checked, type-changing chains of up to ten callbacks:

```python
"""Example of using multi_callback to combine validators."""

import click

from click_compose import multi_callback


def validate_positive(
    _ctx: click.Context | None,
    _param: click.Parameter | None,
    value: int,
) -> int:
    """Validate that value is positive."""
    if value <= 0:
        msg = "Must be positive"
        raise click.BadParameter(message=msg)
    return value


MAX_VALUE = 100


def validate_max_100(
    _ctx: click.Context | None,
    _param: click.Parameter | None,
    value: int,
) -> int:
    """Validate that value is at most 100."""
    if value > MAX_VALUE:
        msg = "Must be <= 100"
        raise click.BadParameter(message=msg)
    return value


@click.command()
@click.option(
    "--count",
    type=int,
    callback=multi_callback(
        callbacks=(validate_positive, validate_max_100),
    ),
)
def cmd(count: int) -> None:
    """Example command with multiple validators."""
    click.echo(message=f"Count: {count}")
```

### sequence_validator

Apply a validator to each element in a sequence (useful with `multiple=True`):

```python
"""Example of using sequence_validator with multiple values."""

import click

from click_compose import sequence_validator


def validate_positive(
    _ctx: click.Context | None,
    _param: click.Parameter | None,
    value: int,
) -> int:
    """Validate that value is positive."""
    if value <= 0:
        msg = "Must be positive"
        raise click.BadParameter(message=msg)
    return value


@click.command()
@click.option(
    "--numbers",
    multiple=True,
    type=int,
    callback=sequence_validator(validator=validate_positive),
)
def cmd(numbers: tuple[int, ...]) -> None:
    """Example command with sequence validation."""
    click.echo(message=f"Sum: {sum(numbers)}")
```

### deduplicate

Remove duplicates from a sequence while preserving order (useful with `multiple=True`):

```python
"""Example of using ``deduplicate`` to remove duplicate values."""

import click

from click_compose import deduplicate


@click.command()
@click.option(
    "--tags",
    multiple=True,
    type=str,
    callback=deduplicate,
)
def cmd(tags: tuple[str, ...]) -> None:
    """Example command that removes duplicate tags."""
    click.echo(message=f"Unique tags: {', '.join(tags)}")
```

## Documentation

See the [full documentation](https://adamtheturtle.github.io/click-compose/).
