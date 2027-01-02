"""Generated from Smithy shape ``com.amazonaws.auditmanager#URL``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.hyperlink_name
    import capo_auditmanager.types.url_link


class URL(TypedDict, closed=True):
    hyperlink_name: NotRequired["capo_auditmanager.types.hyperlink_name.HyperlinkName"]
    """<p> The name or word that's used as a hyperlink to the URL. </p>"""
    link: NotRequired["capo_auditmanager.types.url_link.UrlLink"]
    """<p> The unique identifier for the internet resource. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> URL:
    out: URL = {}  # type: ignore[typeddict-item]
    if data.get("hyperlinkName") is not None:
        out["hyperlink_name"] = data["hyperlinkName"]
    if data.get("link") is not None:
        out["link"] = data["link"]
    return out
