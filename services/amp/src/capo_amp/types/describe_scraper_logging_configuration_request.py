"""Generated from Smithy shape ``com.amazonaws.amp#DescribeScraperLoggingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amp.types.scraper_id


class DescribeScraperLoggingConfigurationRequest(TypedDict, closed=True):
    scraper_id: "capo_amp.types.scraper_id.ScraperId"
    """<p>The ID of the scraper whose logging configuration will be described.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeScraperLoggingConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeScraperLoggingConfigurationRequest:
    out: DescribeScraperLoggingConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("scraperId") is not None:
        out["scraper_id"] = data["scraperId"]
    else:
        out["scraper_id"] = ""
    return out
