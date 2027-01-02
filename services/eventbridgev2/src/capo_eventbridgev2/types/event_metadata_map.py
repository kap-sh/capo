"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#EventMetadataMap``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_eventbridgev2.types.event_metadata_key
    import capo_eventbridgev2.types.event_metadata_value

EventMetadataMap: TypeAlias = dict[
    "capo_eventbridgev2.types.event_metadata_key.EventMetadataKey",
    "capo_eventbridgev2.types.event_metadata_value.EventMetadataValue",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: EventMetadataMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _redact_sensitive(value: EventMetadataMap) -> dict[str, Any]:
    return dict.fromkeys(value, "*** Sensitive Data Redacted ***")
