"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RunMetadataMap``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.run_metadata_value

RunMetadataMap: TypeAlias = dict[
    "str", "capo_cloudwatchomni.types.run_metadata_value.RunMetadataValue"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: RunMetadataMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_cbor(data: dict) -> RunMetadataMap:
    out: RunMetadataMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out


def _redact_sensitive(value: RunMetadataMap) -> dict[str, Any]:
    return dict.fromkeys(value, "*** Sensitive Data Redacted ***")
