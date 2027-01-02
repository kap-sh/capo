"""Generated from Smithy shape ``com.amazonaws.connecthealth#MedicalScribeSessionControlEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_connecthealth._protocol.eventstream import HeaderValue, Message

if TYPE_CHECKING:
    import capo_connecthealth.types.medical_scribe_session_control_event_type


class MedicalScribeSessionControlEvent(TypedDict, closed=True):
    type: NotRequired[
        "capo_connecthealth.types.medical_scribe_session_control_event_type.MedicalScribeSessionControlEventType"
    ]
    """<p>The type of session control event</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MedicalScribeSessionControlEvent) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_connecthealth.types.medical_scribe_session_control_event_type

        out["type"] = (
            capo_connecthealth.types.medical_scribe_session_control_event_type._serialize_json(
                value["type"]
            )
        )
    return out


def _serialize_event_json(value: MedicalScribeSessionControlEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "sessionControlEvent",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(_serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()
