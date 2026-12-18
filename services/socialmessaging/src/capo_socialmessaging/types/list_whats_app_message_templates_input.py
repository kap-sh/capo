"""Generated from Smithy shape ``com.amazonaws.socialmessaging#ListWhatsAppMessageTemplatesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.linked_whats_app_business_account_id
    import capo_socialmessaging.types.max_results
    import capo_socialmessaging.types.next_token


class ListWhatsAppMessageTemplatesInput(TypedDict, closed=True):
    id: "capo_socialmessaging.types.linked_whats_app_business_account_id.LinkedWhatsAppBusinessAccountId"
    """<p>The ID of the WhatsApp Business Account to list templates for.</p>"""
    next_token: NotRequired["capo_socialmessaging.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""
    max_results: NotRequired["capo_socialmessaging.types.max_results.MaxResults"]
    """<p>The maximum number of results to return per page (1-100).</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListWhatsAppMessageTemplatesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListWhatsAppMessageTemplatesInput:
    out: ListWhatsAppMessageTemplatesInput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
