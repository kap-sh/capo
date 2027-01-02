"""Generated from Smithy shape ``com.amazonaws.lightsail#ContainerServiceMetadataEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.string

ContainerServiceMetadataEntry: TypeAlias = dict[
    "capo_lightsail.types.string.string", "capo_lightsail.types.string.string"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ContainerServiceMetadataEntry:
    out: ContainerServiceMetadataEntry = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
