"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#EventSourceType``."""

from typing import Literal, TypeAlias, cast

"""<p>Origin type of an EventSource.</p> <ul> <li> <p>AWS_SERVICE_EVENTS - Events from an AWS service.</p> </li> <li> <p>PARTNER_EVENTS - Events from a partner event source.</p> </li> <li> <p>WEBHOOK_EVENTS - Events that a third-party provider sends to a webhook URL.</p> </li> </ul>"""
EventSourceType: TypeAlias = Literal[
    "AWS_SERVICE_EVENTS",
    "PARTNER_EVENTS",
    "WEBHOOK_EVENTS",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EventSourceType) -> str:
    return value


def deserialize_cbor(data: str) -> EventSourceType:
    return cast(EventSourceType, data)
