"""Generated from Smithy shape ``com.amazonaws.connect#TransferContactResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.contact_id


class TransferContactResponse(TypedDict, closed=True):
    contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>The identifier of the contact in this instance of Connect Customer. </p>"""
    contact_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the contact.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TransferContactResponse:
    out: TransferContactResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactId") is not None:
        out["contact_id"] = data["ContactId"]
    if data.get("ContactArn") is not None:
        out["contact_arn"] = data["ContactArn"]
    return out
