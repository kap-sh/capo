"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ProfileMetadataAttributeMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.profile_metadata_attribute_name
    import capo_cloudwatchomni.types.profile_metadata_attribute_value

ProfileMetadataAttributeMap: TypeAlias = dict[
    "capo_cloudwatchomni.types.profile_metadata_attribute_name.ProfileMetadataAttributeName",
    "capo_cloudwatchomni.types.profile_metadata_attribute_value.ProfileMetadataAttributeValue",
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ProfileMetadataAttributeMap:
    out: ProfileMetadataAttributeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
