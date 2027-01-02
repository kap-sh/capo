"""Generated from Smithy shape ``com.amazonaws.omics#ListRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.run_list
    import capo_omics.types.run_list_token


class ListRunsResponse(TypedDict, closed=True):
    items: NotRequired["capo_omics.types.run_list.RunList"]
    """<p>A list of runs.</p>"""
    next_token: NotRequired["capo_omics.types.run_list_token.RunListToken"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRunsResponse:
    out: ListRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_omics.types.run_list

        out["items"] = capo_omics.types.run_list._deserialize_json(data["items"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
