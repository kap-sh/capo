"""Generated from Smithy shape ``com.amazonaws.amp#DescribeScraperLoggingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amp.types.scraper_id


class DescribeScraperLoggingConfigurationRequest(TypedDict, closed=True):
    scraper_id: "capo_amp.types.scraper_id.ScraperId"
    """<p>The ID of the scraper whose logging configuration will be described.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeScraperLoggingConfigurationRequest) -> dict:
    out: dict = {}
    return out
