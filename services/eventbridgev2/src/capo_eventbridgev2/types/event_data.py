"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#EventData``."""

from typing import TypeAlias

"""<p>The event data of a raw publish entry, as a base64-encoded blob.</p>"""
EventData: TypeAlias = bytes


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EventData) -> EventData:
    return value
