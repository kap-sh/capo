"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerPersistRoutesAction``."""

from typing import Literal, TypeAlias

RouteServerPersistRoutesAction: TypeAlias = Literal[
    "enable",
    "disable",
    "reset",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: RouteServerPersistRoutesAction) -> str:
    return value


def _serialize_ec2_query(
    value: RouteServerPersistRoutesAction, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
