"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ApprovedCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.capability_definition
    import capo_cloudextensions.types.capability_path

ApprovedCapabilities: TypeAlias = dict[
    "capo_cloudextensions.types.capability_path.CapabilityPath",
    "capo_cloudextensions.types.capability_definition.CapabilityDefinition",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApprovedCapabilities:
    out: ApprovedCapabilities = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_cloudextensions.types.capability_definition

        out[key] = capo_cloudextensions.types.capability_definition._deserialize_json(
            value
        )
    return out
