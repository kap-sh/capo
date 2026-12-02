"""Generated from Smithy shape ``com.amazonaws.continuum#CweList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.cwe_number

CweList: TypeAlias = list["capo_continuum.types.cwe_number.CweNumber"]


# --- restJson1 ser/de ---
def serialize_json(value: CweList) -> list:
    return list(value)


def deserialize_json(data: list) -> CweList:
    return [item for item in data if item is not None]
