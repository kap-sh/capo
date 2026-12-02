"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ProfileMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.profile_metadata

ProfileMetadataList: TypeAlias = list[
    "capo_cloudwatchomni.types.profile_metadata.ProfileMetadata"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProfileMetadataList) -> list:
    import capo_cloudwatchomni.types.profile_metadata

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.profile_metadata.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ProfileMetadataList:
    import capo_cloudwatchomni.types.profile_metadata

    out: ProfileMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.profile_metadata.deserialize_cbor(item))
    return out
