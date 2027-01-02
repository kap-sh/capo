"""Generated from Smithy shape ``com.amazonaws.quicksight#FieldBasedTooltip``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.tooltip_item_list
    import capo_quicksight.types.tooltip_title_type
    import capo_quicksight.types.visibility


class FieldBasedTooltip(TypedDict, closed=True):
    aggregation_visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>The visibility of <code>Show aggregations</code>.</p>"""
    tooltip_title_type: NotRequired[
        "capo_quicksight.types.tooltip_title_type.TooltipTitleType"
    ]
    """<p>The type for the >tooltip title. Choose one of the following options:</p> <ul> <li> <p> <code>NONE</code>: Doesn't use the primary value as the title.</p> </li> <li> <p> <code>PRIMARY_VALUE</code>: Uses primary value as the title.</p> </li> </ul>"""
    tooltip_fields: NotRequired[
        "capo_quicksight.types.tooltip_item_list.TooltipItemList"
    ]
    """<p>The fields configuration in the tooltip.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FieldBasedTooltip) -> dict:
    out: dict = {}
    if "aggregation_visibility" in value:
        import capo_quicksight.types.visibility

        out["AggregationVisibility"] = capo_quicksight.types.visibility._serialize_json(
            value["aggregation_visibility"]
        )
    if "tooltip_title_type" in value:
        import capo_quicksight.types.tooltip_title_type

        out["TooltipTitleType"] = (
            capo_quicksight.types.tooltip_title_type._serialize_json(
                value["tooltip_title_type"]
            )
        )
    if "tooltip_fields" in value:
        import capo_quicksight.types.tooltip_item_list

        out["TooltipFields"] = capo_quicksight.types.tooltip_item_list._serialize_json(
            value["tooltip_fields"]
        )
    return out


def _deserialize_json(data: dict) -> FieldBasedTooltip:
    out: FieldBasedTooltip = {}  # type: ignore[typeddict-item]
    if data.get("AggregationVisibility") is not None:
        import capo_quicksight.types.visibility

        out["aggregation_visibility"] = (
            capo_quicksight.types.visibility._deserialize_json(
                data["AggregationVisibility"]
            )
        )
    if data.get("TooltipTitleType") is not None:
        import capo_quicksight.types.tooltip_title_type

        out["tooltip_title_type"] = (
            capo_quicksight.types.tooltip_title_type._deserialize_json(
                data["TooltipTitleType"]
            )
        )
    if data.get("TooltipFields") is not None:
        import capo_quicksight.types.tooltip_item_list

        out["tooltip_fields"] = (
            capo_quicksight.types.tooltip_item_list._deserialize_json(
                data["TooltipFields"]
            )
        )
    return out
