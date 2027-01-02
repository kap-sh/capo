"""Generated from Smithy shape ``com.amazonaws.quicksight#TooltipItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.column_tooltip_item
    import capo_quicksight.types.field_tooltip_item


class TooltipItem(TypedDict, closed=True):
    field_tooltip_item: NotRequired[
        "capo_quicksight.types.field_tooltip_item.FieldTooltipItem"
    ]
    """<p>The tooltip item for the fields.</p>"""
    column_tooltip_item: NotRequired[
        "capo_quicksight.types.column_tooltip_item.ColumnTooltipItem"
    ]
    """<p>The tooltip item for the columns that are not part of a field well.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TooltipItem) -> dict:
    out: dict = {}
    if "field_tooltip_item" in value:
        import capo_quicksight.types.field_tooltip_item

        out["FieldTooltipItem"] = (
            capo_quicksight.types.field_tooltip_item._serialize_json(
                value["field_tooltip_item"]
            )
        )
    if "column_tooltip_item" in value:
        import capo_quicksight.types.column_tooltip_item

        out["ColumnTooltipItem"] = (
            capo_quicksight.types.column_tooltip_item._serialize_json(
                value["column_tooltip_item"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TooltipItem:
    out: TooltipItem = {}  # type: ignore[typeddict-item]
    if data.get("FieldTooltipItem") is not None:
        import capo_quicksight.types.field_tooltip_item

        out["field_tooltip_item"] = (
            capo_quicksight.types.field_tooltip_item._deserialize_json(
                data["FieldTooltipItem"]
            )
        )
    if data.get("ColumnTooltipItem") is not None:
        import capo_quicksight.types.column_tooltip_item

        out["column_tooltip_item"] = (
            capo_quicksight.types.column_tooltip_item._deserialize_json(
                data["ColumnTooltipItem"]
            )
        )
    return out
