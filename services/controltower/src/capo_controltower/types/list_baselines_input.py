"""Generated from Smithy shape ``com.amazonaws.controltower#ListBaselinesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.list_baselines_max_results


class ListBaselinesInput(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>A pagination token.</p>"""
    max_results: NotRequired[
        "capo_controltower.types.list_baselines_max_results.ListBaselinesMaxResults"
    ]
    """<p>The maximum number of results to be shown.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListBaselinesInput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
