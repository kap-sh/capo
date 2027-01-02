"""Generated from Smithy shape ``com.amazonaws.connect#StartTaskContactResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_id


class StartTaskContactResponse(TypedDict, closed=True):
    contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>The identifier of this contact within the Connect Customer instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartTaskContactResponse:
    out: StartTaskContactResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactId") is not None:
        out["contact_id"] = data["ContactId"]
    return out
