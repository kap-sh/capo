"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ListMemoriesInput``."""

from typing_extensions import NotRequired, TypedDict


class ListMemoriesInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return in a single call. The default value is 10. The maximum value is 50.</p>"""
    next_token: NotRequired["str"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListMemoriesInput) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
