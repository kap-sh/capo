"""Generated from Smithy shape ``com.amazonaws.amp#ScraperSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amp.types.scraper_summary

ScraperSummaryList: TypeAlias = list["capo_amp.types.scraper_summary.ScraperSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScraperSummaryList:
    import capo_amp.types.scraper_summary

    out: ScraperSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amp.types.scraper_summary._deserialize_json(item))
    return out
