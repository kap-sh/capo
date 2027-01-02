"""Generated from Smithy shape ``com.amazonaws.artifact#AgreementTerms``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_artifact.types.long_string_attribute

AgreementTerms: TypeAlias = list[
    "capo_artifact.types.long_string_attribute.LongStringAttribute"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgreementTerms:
    return [item for item in data if item is not None]
