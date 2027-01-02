"""Generated from Smithy shape ``com.amazonaws.amp#DescribeScraperResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_amp.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amp.types.scraper_description


class DescribeScraperResponse(TypedDict, closed=True):
    scraper: "capo_amp.types.scraper_description.ScraperDescription"
    """<p>Contains details about the scraper.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeScraperResponse:
    out: DescribeScraperResponse = {}  # type: ignore[typeddict-item]
    if data.get("scraper") is not None:
        import capo_amp.types.scraper_description

        out["scraper"] = capo_amp.types.scraper_description._deserialize_json(
            data["scraper"]
        )
    else:
        raise DeserializationError("DescribeScraperResponse.scraper required")
    return out
