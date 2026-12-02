"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#RecommendationCitation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.citation_url


class RecommendationCitation(TypedDict, closed=True):
    url: "capo_marketplace_catalog.types.citation_url.CitationUrl"
    """<p>The HTTPS URL of the source.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RecommendationCitation) -> dict:
    out: dict = {}
    out["Url"] = value["url"]
    return out


def deserialize_json(data: dict) -> RecommendationCitation:
    out: RecommendationCitation = {}  # type: ignore[typeddict-item]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    else:
        out["url"] = ""
    return out
