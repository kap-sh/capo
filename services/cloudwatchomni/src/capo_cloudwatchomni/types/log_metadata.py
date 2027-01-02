"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#LogMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.log_metadata_attribute_map


class LogMetadata(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_cloudwatchomni.types.log_metadata_attribute_map.LogMetadataAttributeMap"
    ]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LogMetadata:
    out: LogMetadata = {}  # type: ignore[typeddict-item]
    if data.get("attributes") is not None:
        import capo_cloudwatchomni.types.log_metadata_attribute_map

        out["attributes"] = (
            capo_cloudwatchomni.types.log_metadata_attribute_map._deserialize_cbor(
                data["attributes"]
            )
        )
    return out
