"""Generated from Smithy shape ``com.amazonaws.quicksight#SubtotalOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.pivot_table_field_subtotal_options_list
    import capo_quicksight.types.pivot_table_subtotal_level
    import capo_quicksight.types.string
    import capo_quicksight.types.table_cell_style
    import capo_quicksight.types.table_style_target_list
    import capo_quicksight.types.visibility


class SubtotalOptions(TypedDict, closed=True):
    totals_visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>The visibility configuration for the subtotal cells.</p>"""
    custom_label: NotRequired["capo_quicksight.types.string.String"]
    """<p>The custom label string for the subtotal cells.</p>"""
    field_level: NotRequired[
        "capo_quicksight.types.pivot_table_subtotal_level.PivotTableSubtotalLevel"
    ]
    """<p>The field level (all, custom, last) for the subtotal cells.</p>"""
    field_level_options: NotRequired[
        "capo_quicksight.types.pivot_table_field_subtotal_options_list.PivotTableFieldSubtotalOptionsList"
    ]
    """<p>The optional configuration of subtotal cells.</p>"""
    total_cell_style: NotRequired[
        "capo_quicksight.types.table_cell_style.TableCellStyle"
    ]
    """<p>The cell styling options for the subtotal cells.</p>"""
    value_cell_style: NotRequired[
        "capo_quicksight.types.table_cell_style.TableCellStyle"
    ]
    """<p>The cell styling options for the subtotals of value cells.</p>"""
    metric_header_cell_style: NotRequired[
        "capo_quicksight.types.table_cell_style.TableCellStyle"
    ]
    """<p>The cell styling options for the subtotals of header cells.</p>"""
    style_targets: NotRequired[
        "capo_quicksight.types.table_style_target_list.TableStyleTargetList"
    ]
    """<p>The style targets options for subtotals.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SubtotalOptions) -> dict:
    out: dict = {}
    if "totals_visibility" in value:
        import capo_quicksight.types.visibility

        out["TotalsVisibility"] = capo_quicksight.types.visibility._serialize_json(
            value["totals_visibility"]
        )
    if "custom_label" in value:
        out["CustomLabel"] = value["custom_label"]
    if "field_level" in value:
        import capo_quicksight.types.pivot_table_subtotal_level

        out["FieldLevel"] = (
            capo_quicksight.types.pivot_table_subtotal_level._serialize_json(
                value["field_level"]
            )
        )
    if "field_level_options" in value:
        import capo_quicksight.types.pivot_table_field_subtotal_options_list

        out["FieldLevelOptions"] = (
            capo_quicksight.types.pivot_table_field_subtotal_options_list._serialize_json(
                value["field_level_options"]
            )
        )
    if "total_cell_style" in value:
        import capo_quicksight.types.table_cell_style

        out["TotalCellStyle"] = capo_quicksight.types.table_cell_style._serialize_json(
            value["total_cell_style"]
        )
    if "value_cell_style" in value:
        import capo_quicksight.types.table_cell_style

        out["ValueCellStyle"] = capo_quicksight.types.table_cell_style._serialize_json(
            value["value_cell_style"]
        )
    if "metric_header_cell_style" in value:
        import capo_quicksight.types.table_cell_style

        out["MetricHeaderCellStyle"] = (
            capo_quicksight.types.table_cell_style._serialize_json(
                value["metric_header_cell_style"]
            )
        )
    if "style_targets" in value:
        import capo_quicksight.types.table_style_target_list

        out["StyleTargets"] = (
            capo_quicksight.types.table_style_target_list._serialize_json(
                value["style_targets"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SubtotalOptions:
    out: SubtotalOptions = {}  # type: ignore[typeddict-item]
    if data.get("TotalsVisibility") is not None:
        import capo_quicksight.types.visibility

        out["totals_visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["TotalsVisibility"]
        )
    if data.get("CustomLabel") is not None:
        out["custom_label"] = data["CustomLabel"]
    if data.get("FieldLevel") is not None:
        import capo_quicksight.types.pivot_table_subtotal_level

        out["field_level"] = (
            capo_quicksight.types.pivot_table_subtotal_level._deserialize_json(
                data["FieldLevel"]
            )
        )
    if data.get("FieldLevelOptions") is not None:
        import capo_quicksight.types.pivot_table_field_subtotal_options_list

        out["field_level_options"] = (
            capo_quicksight.types.pivot_table_field_subtotal_options_list._deserialize_json(
                data["FieldLevelOptions"]
            )
        )
    if data.get("TotalCellStyle") is not None:
        import capo_quicksight.types.table_cell_style

        out["total_cell_style"] = (
            capo_quicksight.types.table_cell_style._deserialize_json(
                data["TotalCellStyle"]
            )
        )
    if data.get("ValueCellStyle") is not None:
        import capo_quicksight.types.table_cell_style

        out["value_cell_style"] = (
            capo_quicksight.types.table_cell_style._deserialize_json(
                data["ValueCellStyle"]
            )
        )
    if data.get("MetricHeaderCellStyle") is not None:
        import capo_quicksight.types.table_cell_style

        out["metric_header_cell_style"] = (
            capo_quicksight.types.table_cell_style._deserialize_json(
                data["MetricHeaderCellStyle"]
            )
        )
    if data.get("StyleTargets") is not None:
        import capo_quicksight.types.table_style_target_list

        out["style_targets"] = (
            capo_quicksight.types.table_style_target_list._deserialize_json(
                data["StyleTargets"]
            )
        )
    return out
