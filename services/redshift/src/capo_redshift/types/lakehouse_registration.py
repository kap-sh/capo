"""Generated from Smithy shape ``com.amazonaws.redshift#LakehouseRegistration``."""

from typing import Literal, TypeAlias

LakehouseRegistration: TypeAlias = Literal[
    "Register",
    "Deregister",
]


# --- awsQuery ser/de ---
def to_query_text(value: LakehouseRegistration) -> str:
    return value


def serialize_query(
    value: LakehouseRegistration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
