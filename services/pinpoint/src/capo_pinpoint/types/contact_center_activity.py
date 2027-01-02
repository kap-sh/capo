"""Generated from Smithy shape ``com.amazonaws.pinpoint#ContactCenterActivity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class ContactCenterActivity(TypedDict, closed=True):
    next_activity: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the next activity to perform after the this activity.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContactCenterActivity) -> dict:
    out: dict = {}
    if "next_activity" in value:
        out["NextActivity"] = value["next_activity"]
    return out


def _deserialize_json(data: dict) -> ContactCenterActivity:
    out: ContactCenterActivity = {}  # type: ignore[typeddict-item]
    if data.get("NextActivity") is not None:
        out["next_activity"] = data["NextActivity"]
    return out
