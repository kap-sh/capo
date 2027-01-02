"""Generated from Smithy shape ``com.amazonaws.lakeformation#ListTableStorageOptimizersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.storage_optimizer_list
    import capo_lakeformation.types.token


class ListTableStorageOptimizersResponse(TypedDict, closed=True):
    storage_optimizer_list: NotRequired[
        "capo_lakeformation.types.storage_optimizer_list.StorageOptimizerList"
    ]
    """<p>A list of the storage optimizers associated with a table.</p>"""
    next_token: NotRequired["capo_lakeformation.types.token.Token"]
    """<p>A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTableStorageOptimizersResponse:
    out: ListTableStorageOptimizersResponse = {}  # type: ignore[typeddict-item]
    if data.get("StorageOptimizerList") is not None:
        import capo_lakeformation.types.storage_optimizer_list

        out["storage_optimizer_list"] = (
            capo_lakeformation.types.storage_optimizer_list._deserialize_json(
                data["StorageOptimizerList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
