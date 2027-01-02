"""Generated from Smithy shape ``com.amazonaws.context#Metadata``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.any_value
    import capo_context.types.metadata_key

Metadata: TypeAlias = dict[
    "capo_context.types.metadata_key.MetadataKey",
    "capo_context.types.any_value.AnyValue",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: Metadata) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_context.types.any_value

        out[key] = capo_context.types.any_value._serialize_cbor(value)
    return out


def _deserialize_cbor(data: dict) -> Metadata:
    out: Metadata = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_context.types.any_value

        out[key] = capo_context.types.any_value._deserialize_cbor(value)
    return out


def _redact_sensitive(value: Metadata) -> dict[str, Any]:
    return dict.fromkeys(value, "*** Sensitive Data Redacted ***")
