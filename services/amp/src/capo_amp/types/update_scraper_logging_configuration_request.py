"""Generated from Smithy shape ``com.amazonaws.amp#UpdateScraperLoggingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amp.types.scraper_components
    import capo_amp.types.scraper_id
    import capo_amp.types.scraper_logging_destination


class UpdateScraperLoggingConfigurationRequest(TypedDict, closed=True):
    scraper_id: "capo_amp.types.scraper_id.ScraperId"
    """<p>The ID of the scraper whose logging configuration will be updated.</p>"""
    logging_destination: (
        "capo_amp.types.scraper_logging_destination.ScraperLoggingDestination"
    )
    """<p>The destination where scraper logs will be sent.</p>"""
    scraper_components: NotRequired[
        "capo_amp.types.scraper_components.ScraperComponents"
    ]
    """<p>The list of scraper components to configure for logging.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateScraperLoggingConfigurationRequest) -> dict:
    out: dict = {}
    import capo_amp.types.scraper_logging_destination

    out["loggingDestination"] = (
        capo_amp.types.scraper_logging_destination._serialize_json(
            value["logging_destination"]
        )
    )
    if "scraper_components" in value:
        import capo_amp.types.scraper_components

        out["scraperComponents"] = capo_amp.types.scraper_components._serialize_json(
            value["scraper_components"]
        )
    return out
