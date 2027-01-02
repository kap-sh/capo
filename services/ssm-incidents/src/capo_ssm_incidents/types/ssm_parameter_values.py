"""Generated from Smithy shape ``com.amazonaws.ssmincidents#SsmParameterValues``."""

from typing import TypeAlias

SsmParameterValues: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: SsmParameterValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> SsmParameterValues:
    return [item for item in data if item is not None]
