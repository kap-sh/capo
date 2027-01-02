"""Generated from Smithy shape ``com.amazonaws.braket#HybridJobAdditionalAttributeNamesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_braket.types.hybrid_job_additional_attribute_name

HybridJobAdditionalAttributeNamesList: TypeAlias = list[
    "capo_braket.types.hybrid_job_additional_attribute_name.HybridJobAdditionalAttributeName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HybridJobAdditionalAttributeNamesList) -> list:
    return list(value)
