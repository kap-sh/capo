"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ListServiceIndexesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.index_list


class ListServiceIndexesOutput(TypedDict, closed=True):
    indexes: NotRequired["capo_resource_explorer_2.types.index_list.IndexList"]
    """<p>A list of <code>Index</code> objects that describe the Resource Explorer indexes found in the specified Regions.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token to use in a subsequent <code>ListServiceIndexes</code> request to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListServiceIndexesOutput:
    out: ListServiceIndexesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Indexes") is not None:
        import capo_resource_explorer_2.types.index_list

        out["indexes"] = capo_resource_explorer_2.types.index_list._deserialize_json(
            data["Indexes"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
