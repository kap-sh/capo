"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ListServiceViewsInput``."""

from typing_extensions import NotRequired, TypedDict


class ListServiceViewsInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of service view results to return in a single response. Valid values are between <code>1</code> and <code>50</code>.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token from a previous <code>ListServiceViews</code> response. Use this token to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListServiceViewsInput) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
