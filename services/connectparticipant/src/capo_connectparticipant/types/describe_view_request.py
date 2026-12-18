"""Generated from Smithy shape ``com.amazonaws.connectparticipant#DescribeViewRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.participant_token
    import capo_connectparticipant.types.view_token


class DescribeViewRequest(TypedDict, closed=True):
    view_token: "capo_connectparticipant.types.view_token.ViewToken"
    """<p>An encrypted token originating from the interactive message of a ShowView block operation. Represents the desired view.</p>"""
    connection_token: "capo_connectparticipant.types.participant_token.ParticipantToken"
    """<p>The connection token.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeViewRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeViewRequest:
    out: DescribeViewRequest = {}  # type: ignore[typeddict-item]
    if data.get("ViewToken") is not None:
        out["view_token"] = data["ViewToken"]
    else:
        out["view_token"] = ""
    return out
