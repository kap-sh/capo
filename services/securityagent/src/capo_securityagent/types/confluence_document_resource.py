"""Generated from Smithy shape ``com.amazonaws.securityagent#ConfluenceDocumentResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.provider_resource_name


class ConfluenceDocumentResource(TypedDict, closed=True):
    name: "capo_securityagent.types.provider_resource_name.ProviderResourceName"
    space_key: "str"
    """<p>The Confluence space key containing the document.</p>"""
    page_id: "str"
    """<p>The Confluence page identifier.</p>"""
    title: NotRequired["str"]
    """<p>The display title of the Confluence page.</p>"""
    space_title: NotRequired["str"]
    """<p>The display title of the Confluence space.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConfluenceDocumentResource) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["spaceKey"] = value["space_key"]
    out["pageId"] = value["page_id"]
    if "title" in value:
        out["title"] = value["title"]
    if "space_title" in value:
        out["spaceTitle"] = value["space_title"]
    return out
