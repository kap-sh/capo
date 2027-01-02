"""Generated from Smithy shape ``com.amazonaws.amp#ListScrapersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amp.types.pagination_token
    import capo_amp.types.scraper_summary_list


class ListScrapersResponse(TypedDict, closed=True):
    scrapers: "capo_amp.types.scraper_summary_list.ScraperSummaryList"
    """<p>A list of <code>ScraperSummary</code> structures giving information about scrapers in the account that match the filters provided.</p>"""
    next_token: NotRequired["capo_amp.types.pagination_token.PaginationToken"]
    """<p>A token indicating that there are more results to retrieve. You can use this token as part of your next <code>ListScrapers</code> operation to retrieve those results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListScrapersResponse:
    out: ListScrapersResponse = {}  # type: ignore[typeddict-item]
    if data.get("scrapers") is not None:
        import capo_amp.types.scraper_summary_list

        out["scrapers"] = capo_amp.types.scraper_summary_list._deserialize_json(
            data["scrapers"]
        )
    else:
        out["scrapers"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
