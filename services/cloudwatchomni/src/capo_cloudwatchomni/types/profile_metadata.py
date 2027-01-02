"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ProfileMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.profile_metadata_attribute_map


class ProfileMetadata(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_cloudwatchomni.types.profile_metadata_attribute_map.ProfileMetadataAttributeMap"
    ]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ProfileMetadata:
    out: ProfileMetadata = {}  # type: ignore[typeddict-item]
    if data.get("attributes") is not None:
        import capo_cloudwatchomni.types.profile_metadata_attribute_map

        out["attributes"] = (
            capo_cloudwatchomni.types.profile_metadata_attribute_map._deserialize_cbor(
                data["attributes"]
            )
        )
    return out
