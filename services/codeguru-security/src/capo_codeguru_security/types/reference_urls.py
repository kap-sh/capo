"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#ReferenceUrls``."""

from typing import TypeAlias

ReferenceUrls: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReferenceUrls:
    return [item for item in data if item is not None]
