"""Generated from Smithy shape ``com.amazonaws.quicksight#ColumnTooltipItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.aggregation_function
    import capo_quicksight.types.column_identifier
    import capo_quicksight.types.string
    import capo_quicksight.types.tooltip_target
    import capo_quicksight.types.visibility


class ColumnTooltipItem(TypedDict, closed=True):
    column: "capo_quicksight.types.column_identifier.ColumnIdentifier"
    """<p>The target column of the tooltip item.</p>"""
    label: NotRequired["capo_quicksight.types.string.String"]
    """<p>The label of the tooltip item.</p>"""
    visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>The visibility of the tooltip item.</p>"""
    aggregation: NotRequired[
        "capo_quicksight.types.aggregation_function.AggregationFunction"
    ]
    """<p>The aggregation function of the column tooltip item.</p>"""
    tooltip_target: NotRequired["capo_quicksight.types.tooltip_target.TooltipTarget"]
    """<p>Determines the target of the column tooltip item in a combo chart visual.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnTooltipItem) -> dict:
    out: dict = {}
    import capo_quicksight.types.column_identifier

    out["Column"] = capo_quicksight.types.column_identifier._serialize_json(
        value["column"]
    )
    if "label" in value:
        out["Label"] = value["label"]
    if "visibility" in value:
        import capo_quicksight.types.visibility

        out["Visibility"] = capo_quicksight.types.visibility._serialize_json(
            value["visibility"]
        )
    if "aggregation" in value:
        import capo_quicksight.types.aggregation_function

        out["Aggregation"] = capo_quicksight.types.aggregation_function._serialize_json(
            value["aggregation"]
        )
    if "tooltip_target" in value:
        import capo_quicksight.types.tooltip_target

        out["TooltipTarget"] = capo_quicksight.types.tooltip_target._serialize_json(
            value["tooltip_target"]
        )
    return out


def _deserialize_json(data: dict) -> ColumnTooltipItem:
    out: ColumnTooltipItem = {}  # type: ignore[typeddict-item]
    if data.get("Column") is not None:
        import capo_quicksight.types.column_identifier

        out["column"] = capo_quicksight.types.column_identifier._deserialize_json(
            data["Column"]
        )
    else:
        raise DeserializationError("ColumnTooltipItem.column required")
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    if data.get("Visibility") is not None:
        import capo_quicksight.types.visibility

        out["visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["Visibility"]
        )
    if data.get("Aggregation") is not None:
        import capo_quicksight.types.aggregation_function

        out["aggregation"] = (
            capo_quicksight.types.aggregation_function._deserialize_json(
                data["Aggregation"]
            )
        )
    if data.get("TooltipTarget") is not None:
        import capo_quicksight.types.tooltip_target

        out["tooltip_target"] = capo_quicksight.types.tooltip_target._deserialize_json(
            data["TooltipTarget"]
        )
    return out
