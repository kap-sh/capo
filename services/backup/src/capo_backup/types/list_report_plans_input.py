"""Generated from Smithy shape ``com.amazonaws.backup#ListReportPlansInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.max_results
    import capo_backup.types.string


class ListReportPlansInput(TypedDict, closed=True):
    max_results: NotRequired["capo_backup.types.max_results.MaxResults"]
    """<p>The number of desired results from 1 to 1000. Optional. If unspecified, the query will return 1 MB of data.</p>"""
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListReportPlansInput) -> dict:
    out: dict = {}
    return out
