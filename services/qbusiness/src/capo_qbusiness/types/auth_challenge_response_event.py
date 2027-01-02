"""Generated from Smithy shape ``com.amazonaws.qbusiness#AuthChallengeResponseEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_qbusiness._protocol.eventstream import HeaderValue, Message

if TYPE_CHECKING:
    import capo_qbusiness.types.authorization_response_map


class AuthChallengeResponseEvent(TypedDict, closed=True):
    response_map: (
        "capo_qbusiness.types.authorization_response_map.AuthorizationResponseMap"
    )
    """<p>The mapping of key-value pairs in an authentication challenge response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AuthChallengeResponseEvent) -> dict:
    out: dict = {}
    import capo_qbusiness.types.authorization_response_map

    out["responseMap"] = (
        capo_qbusiness.types.authorization_response_map._serialize_json(
            value["response_map"]
        )
    )
    return out


def _serialize_event_json(value: AuthChallengeResponseEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "authChallengeResponseEvent",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(_serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()
