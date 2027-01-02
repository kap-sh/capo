"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ProfileMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.profile_metadata

ProfileMetadataList: TypeAlias = list[
    "capo_cloudwatchomni.types.profile_metadata.ProfileMetadata"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProfileMetadataList:
    import capo_cloudwatchomni.types.profile_metadata

    out: ProfileMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.profile_metadata._deserialize_cbor(item))
    return out
