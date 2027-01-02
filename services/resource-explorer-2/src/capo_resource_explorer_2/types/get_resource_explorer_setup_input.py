"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#GetResourceExplorerSetupInput``."""

from typing_extensions import NotRequired, TypedDict


class GetResourceExplorerSetupInput(TypedDict, closed=True):
    task_id: "str"
    """<p>The unique identifier of the setup task to retrieve status information for. This ID is returned by <code>CreateResourceExplorerSetup</code> or <code>DeleteResourceExplorerSetup</code> operations.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of Region status results to return in a single response. Valid values are between <code>1</code> and <code>100</code>.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token from a previous <code>GetResourceExplorerSetup</code> response. Use this token to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetResourceExplorerSetupInput) -> dict:
    out: dict = {}
    out["TaskId"] = value["task_id"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
