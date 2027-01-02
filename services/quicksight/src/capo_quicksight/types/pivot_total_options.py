"""Generated from Smithy shape ``com.amazonaws.quicksight#PivotTotalOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.string
    import capo_quicksight.types.table_cell_style
    import capo_quicksight.types.table_totals_placement
    import capo_quicksight.types.table_totals_scroll_status
    import capo_quicksight.types.total_aggregation_option_list
    import capo_quicksight.types.visibility


class PivotTotalOptions(TypedDict, closed=True):
    totals_visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>The visibility configuration for the total cells.</p>"""
    placement: NotRequired[
        "capo_quicksight.types.table_totals_placement.TableTotalsPlacement"
    ]
    """<p>The placement (start, end) for the total cells.</p>"""
    scroll_status: NotRequired[
        "capo_quicksight.types.table_totals_scroll_status.TableTotalsScrollStatus"
    ]
    """<p>The scroll status (pinned, scrolled) for the total cells.</p>"""
    custom_label: NotRequired["capo_quicksight.types.string.String"]
    """<p>The custom label string for the total cells.</p>"""
    total_cell_style: NotRequired[
        "capo_quicksight.types.table_cell_style.TableCellStyle"
    ]
    """<p>The cell styling options for the total cells.</p>"""
    value_cell_style: NotRequired[
        "capo_quicksight.types.table_cell_style.TableCellStyle"
    ]
    """<p>The cell styling options for the totals of value cells.</p>"""
    metric_header_cell_style: NotRequired[
        "capo_quicksight.types.table_cell_style.TableCellStyle"
    ]
    """<p>The cell styling options for the total of header cells.</p>"""
    total_aggregation_options: NotRequired[
        "capo_quicksight.types.total_aggregation_option_list.TotalAggregationOptionList"
    ]
    """<p>The total aggregation options for each value field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PivotTotalOptions) -> dict:
    out: dict = {}
    if "totals_visibility" in value:
        import capo_quicksight.types.visibility

        out["TotalsVisibility"] = capo_quicksight.types.visibility._serialize_json(
            value["totals_visibility"]
        )
    if "placement" in value:
        import capo_quicksight.types.table_totals_placement

        out["Placement"] = capo_quicksight.types.table_totals_placement._serialize_json(
            value["placement"]
        )
    if "scroll_status" in value:
        import capo_quicksight.types.table_totals_scroll_status

        out["ScrollStatus"] = (
            capo_quicksight.types.table_totals_scroll_status._serialize_json(
                value["scroll_status"]
            )
        )
    if "custom_label" in value:
        out["CustomLabel"] = value["custom_label"]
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
    if "total_aggregation_options" in value:
        import capo_quicksight.types.total_aggregation_option_list

        out["TotalAggregationOptions"] = (
            capo_quicksight.types.total_aggregation_option_list._serialize_json(
                value["total_aggregation_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PivotTotalOptions:
    out: PivotTotalOptions = {}  # type: ignore[typeddict-item]
    if data.get("TotalsVisibility") is not None:
        import capo_quicksight.types.visibility

        out["totals_visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["TotalsVisibility"]
        )
    if data.get("Placement") is not None:
        import capo_quicksight.types.table_totals_placement

        out["placement"] = (
            capo_quicksight.types.table_totals_placement._deserialize_json(
                data["Placement"]
            )
        )
    if data.get("ScrollStatus") is not None:
        import capo_quicksight.types.table_totals_scroll_status

        out["scroll_status"] = (
            capo_quicksight.types.table_totals_scroll_status._deserialize_json(
                data["ScrollStatus"]
            )
        )
    if data.get("CustomLabel") is not None:
        out["custom_label"] = data["CustomLabel"]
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
    if data.get("TotalAggregationOptions") is not None:
        import capo_quicksight.types.total_aggregation_option_list

        out["total_aggregation_options"] = (
            capo_quicksight.types.total_aggregation_option_list._deserialize_json(
                data["TotalAggregationOptions"]
            )
        )
    return out
