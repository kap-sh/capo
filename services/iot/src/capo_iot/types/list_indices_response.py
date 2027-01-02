"""Generated from Smithy shape ``com.amazonaws.iot#ListIndicesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.index_names_list
    import capo_iot.types.next_token


class ListIndicesResponse(TypedDict, closed=True):
    index_names: NotRequired["capo_iot.types.index_names_list.IndexNamesList"]
    """<p>The index names.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token used to get the next set of results, or <code>null</code> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIndicesResponse:
    out: ListIndicesResponse = {}  # type: ignore[typeddict-item]
    if data.get("indexNames") is not None:
        import capo_iot.types.index_names_list

        out["index_names"] = capo_iot.types.index_names_list._deserialize_json(
            data["indexNames"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
