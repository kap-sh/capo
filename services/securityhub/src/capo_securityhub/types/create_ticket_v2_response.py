"""Generated from Smithy shape ``com.amazonaws.securityhub#CreateTicketV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class CreateTicketV2Response(TypedDict, closed=True):
    ticket_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ID for the ticketv2.</p>"""
    ticket_src_url: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The url to the created ticket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTicketV2Response:
    out: CreateTicketV2Response = {}  # type: ignore[typeddict-item]
    if data.get("TicketId") is not None:
        out["ticket_id"] = data["TicketId"]
    if data.get("TicketSrcUrl") is not None:
        out["ticket_src_url"] = data["TicketSrcUrl"]
    return out
