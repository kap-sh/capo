"""Generated from Smithy shape ``com.amazonaws.redshift#LakehouseRegistration``."""

from typing import Literal, TypeAlias

LakehouseRegistration: TypeAlias = Literal[
    "Register",
    "Deregister",
]


# --- awsQuery ser/de ---
def _to_query_text(value: LakehouseRegistration) -> str:
    return value


def _serialize_query(
    value: LakehouseRegistration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
