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
def serialize_json(input_to_serialize: ApprovedCapabilities) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_cloudextensions.types.capability_definition

        out[key] = capo_cloudextensions.types.capability_definition.serialize_json(
            value
        )
    return out


def deserialize_json(data: dict) -> ApprovedCapabilities:
    out: ApprovedCapabilities = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_cloudextensions.types.capability_definition

        out[key] = capo_cloudextensions.types.capability_definition.deserialize_json(
            value
        )
    return out
