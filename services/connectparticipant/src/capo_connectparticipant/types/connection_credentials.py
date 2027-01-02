"""Generated from Smithy shape ``com.amazonaws.connectparticipant#ConnectionCredentials``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.iso8601_datetime
    import capo_connectparticipant.types.participant_token


class ConnectionCredentials(TypedDict, closed=True):
    connection_token: NotRequired[
        "capo_connectparticipant.types.participant_token.ParticipantToken"
    ]
    """<p>The connection token.</p>"""
    expiry: NotRequired[
        "capo_connectparticipant.types.iso8601_datetime.ISO8601Datetime"
    ]
    """<p>The expiration of the token.</p> <p>It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For example, 2019-11-08T02:41:28.172Z.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectionCredentials:
    out: ConnectionCredentials = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionToken") is not None:
        out["connection_token"] = data["ConnectionToken"]
    if data.get("Expiry") is not None:
        out["expiry"] = data["Expiry"]
    return out
