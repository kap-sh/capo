"""Generated from Smithy shape ``com.amazonaws.quicksight#ItemsLimitConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.long
    import capo_quicksight.types.other_categories


class ItemsLimitConfiguration(TypedDict, closed=True):
    items_limit: NotRequired["capo_quicksight.types.long.Long"]
    """<p>The limit on how many items of a field are showed in the chart. For example, the number of slices that are displayed in a pie chart.</p>"""
    other_categories: NotRequired[
        "capo_quicksight.types.other_categories.OtherCategories"
    ]
    """<p>The <code>Show other</code> of an axis in the chart. Choose one of the following options:</p> <ul> <li> <p> <code>INCLUDE</code> </p> </li> <li> <p> <code>EXCLUDE</code> </p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ItemsLimitConfiguration) -> dict:
    out: dict = {}
    if "items_limit" in value:
        out["ItemsLimit"] = value["items_limit"]
    if "other_categories" in value:
        import capo_quicksight.types.other_categories

        out["OtherCategories"] = capo_quicksight.types.other_categories._serialize_json(
            value["other_categories"]
        )
    return out


def _deserialize_json(data: dict) -> ItemsLimitConfiguration:
    out: ItemsLimitConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ItemsLimit") is not None:
        out["items_limit"] = data["ItemsLimit"]
    if data.get("OtherCategories") is not None:
        import capo_quicksight.types.other_categories

        out["other_categories"] = (
            capo_quicksight.types.other_categories._deserialize_json(
                data["OtherCategories"]
            )
        )
    return out
