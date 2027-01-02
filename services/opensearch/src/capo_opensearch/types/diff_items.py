"""Generated from Smithy shape ``com.amazonaws.opensearch#DiffItems``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.diff_item_name_list
    import capo_opensearch.types.divergent_item_list


class DiffItems(TypedDict, closed=True):
    source_only: NotRequired[
        "capo_opensearch.types.diff_item_name_list.DiffItemNameList"
    ]
    """<p>The names of items that exist only on the source domain.</p>"""
    target_only: NotRequired[
        "capo_opensearch.types.diff_item_name_list.DiffItemNameList"
    ]
    """<p>The names of items that exist only on the target domain.</p>"""
    diverged: NotRequired["capo_opensearch.types.divergent_item_list.DivergentItemList"]
    """<p>The items that exist on both domains but differ, with the diverging fields.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DiffItems:
    out: DiffItems = {}  # type: ignore[typeddict-item]
    if data.get("SourceOnly") is not None:
        import capo_opensearch.types.diff_item_name_list

        out["source_only"] = (
            capo_opensearch.types.diff_item_name_list._deserialize_json(
                data["SourceOnly"]
            )
        )
    if data.get("TargetOnly") is not None:
        import capo_opensearch.types.diff_item_name_list

        out["target_only"] = (
            capo_opensearch.types.diff_item_name_list._deserialize_json(
                data["TargetOnly"]
            )
        )
    if data.get("Diverged") is not None:
        import capo_opensearch.types.divergent_item_list

        out["diverged"] = capo_opensearch.types.divergent_item_list._deserialize_json(
            data["Diverged"]
        )
    return out
