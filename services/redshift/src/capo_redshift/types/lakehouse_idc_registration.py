"""Generated from Smithy shape ``com.amazonaws.redshift#LakehouseIdcRegistration``."""

from typing import Literal, TypeAlias

LakehouseIdcRegistration: TypeAlias = Literal[
    "Associate",
    "Disassociate",
]


# --- awsQuery ser/de ---
def _to_query_text(value: LakehouseIdcRegistration) -> str:
    return value


def _serialize_query(
    value: LakehouseIdcRegistration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
