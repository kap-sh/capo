"""Generated from Smithy shape ``com.amazonaws.quicksight#InnerFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.category_inner_filter


class InnerFilter(TypedDict, closed=True):
    category_inner_filter: NotRequired[
        "capo_quicksight.types.category_inner_filter.CategoryInnerFilter"
    ]
    """<p>A <code>CategoryInnerFilter</code> filters text values for the <code>NestedFilter</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InnerFilter) -> dict:
    out: dict = {}
    if "category_inner_filter" in value:
        import capo_quicksight.types.category_inner_filter

        out["CategoryInnerFilter"] = (
            capo_quicksight.types.category_inner_filter._serialize_json(
                value["category_inner_filter"]
            )
        )
    return out


def _deserialize_json(data: dict) -> InnerFilter:
    out: InnerFilter = {}  # type: ignore[typeddict-item]
    if data.get("CategoryInnerFilter") is not None:
        import capo_quicksight.types.category_inner_filter

        out["category_inner_filter"] = (
            capo_quicksight.types.category_inner_filter._deserialize_json(
                data["CategoryInnerFilter"]
            )
        )
    return out
