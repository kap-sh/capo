"""Generated from Smithy shape ``com.amazonaws.sesv2#EventDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.bounce
    import capo_sesv2.types.complaint


class EventDetails(TypedDict, closed=True):
    bounce: NotRequired["capo_sesv2.types.bounce.Bounce"]
    """<p>Information about a <code>Bounce</code> event.</p>"""
    complaint: NotRequired["capo_sesv2.types.complaint.Complaint"]
    """<p>Information about a <code>Complaint</code> event.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EventDetails:
    out: EventDetails = {}  # type: ignore[typeddict-item]
    if data.get("Bounce") is not None:
        import capo_sesv2.types.bounce

        out["bounce"] = capo_sesv2.types.bounce._deserialize_json(data["Bounce"])
    if data.get("Complaint") is not None:
        import capo_sesv2.types.complaint

        out["complaint"] = capo_sesv2.types.complaint._deserialize_json(
            data["Complaint"]
        )
    return out
