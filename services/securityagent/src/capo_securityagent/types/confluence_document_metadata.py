"""Generated from Smithy shape ``com.amazonaws.securityagent#ConfluenceDocumentMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.provider_resource_id
    import capo_securityagent.types.provider_resource_name


class ConfluenceDocumentMetadata(TypedDict, closed=True):
    name: "capo_securityagent.types.provider_resource_name.ProviderResourceName"
    provider_resource_id: (
        "capo_securityagent.types.provider_resource_id.ProviderResourceId"
    )
    space_key: "str"
    """<p>The Confluence space key containing the document.</p>"""
    page_id: "str"
    """<p>The Confluence page identifier.</p>"""
    title: NotRequired["str"]
    """<p>The display title of the Confluence page.</p>"""
    space_title: NotRequired["str"]
    """<p>The display title of the Confluence space.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfluenceDocumentMetadata:
    out: ConfluenceDocumentMetadata = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("providerResourceId") is not None:
        out["provider_resource_id"] = data["providerResourceId"]
    else:
        out["provider_resource_id"] = ""
    if data.get("spaceKey") is not None:
        out["space_key"] = data["spaceKey"]
    else:
        out["space_key"] = ""
    if data.get("pageId") is not None:
        out["page_id"] = data["pageId"]
    else:
        out["page_id"] = ""
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("spaceTitle") is not None:
        out["space_title"] = data["spaceTitle"]
    return out
