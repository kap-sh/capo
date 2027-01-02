"""Generated from Smithy shape ``com.amazonaws.connect#DisconnectDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.potential_disconnect_issue


class DisconnectDetails(TypedDict, closed=True):
    potential_disconnect_issue: NotRequired[
        "capo_connect.types.potential_disconnect_issue.PotentialDisconnectIssue"
    ]
    """<p>Indicates the potential disconnection issues for a call. This field is not populated if the service does not detect potential issues.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisconnectDetails:
    out: DisconnectDetails = {}  # type: ignore[typeddict-item]
    if data.get("PotentialDisconnectIssue") is not None:
        out["potential_disconnect_issue"] = data["PotentialDisconnectIssue"]
    return out
