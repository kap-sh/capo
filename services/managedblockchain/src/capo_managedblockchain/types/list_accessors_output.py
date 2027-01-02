"""Generated from Smithy shape ``com.amazonaws.managedblockchain#ListAccessorsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.accessor_summary_list
    import capo_managedblockchain.types.pagination_token


class ListAccessorsOutput(TypedDict, closed=True):
    accessors: NotRequired[
        "capo_managedblockchain.types.accessor_summary_list.AccessorSummaryList"
    ]
    """<p>An array of AccessorSummary objects that contain configuration properties for each accessor.</p>"""
    next_token: NotRequired[
        "capo_managedblockchain.types.pagination_token.PaginationToken"
    ]
    """<p> The pagination token that indicates the next set of results to retrieve. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAccessorsOutput:
    out: ListAccessorsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Accessors") is not None:
        import capo_managedblockchain.types.accessor_summary_list

        out["accessors"] = (
            capo_managedblockchain.types.accessor_summary_list._deserialize_json(
                data["Accessors"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
