"""Generated from Smithy shape ``com.amazonaws.context#TraceMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.trace_metadata_key
    import capo_context.types.trace_metadata_value

TraceMetadata: TypeAlias = dict[
    "capo_context.types.trace_metadata_key.TraceMetadataKey",
    "capo_context.types.trace_metadata_value.TraceMetadataValue",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(input_to_serialize: TraceMetadata) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def deserialize_cbor(data: dict) -> TraceMetadata:
    out: TraceMetadata = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
