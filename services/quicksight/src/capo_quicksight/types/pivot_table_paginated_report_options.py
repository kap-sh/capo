"""Generated from Smithy shape ``com.amazonaws.quicksight#PivotTablePaginatedReportOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.visibility


class PivotTablePaginatedReportOptions(TypedDict, closed=True):
    vertical_overflow_visibility: NotRequired[
        "capo_quicksight.types.visibility.Visibility"
    ]
    """<p>The visibility of the printing table overflow across pages.</p>"""
    overflow_column_header_visibility: NotRequired[
        "capo_quicksight.types.visibility.Visibility"
    ]
    """<p>The visibility of the repeating header rows on each page.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PivotTablePaginatedReportOptions) -> dict:
    out: dict = {}
    if "vertical_overflow_visibility" in value:
        import capo_quicksight.types.visibility

        out["VerticalOverflowVisibility"] = (
            capo_quicksight.types.visibility._serialize_json(
                value["vertical_overflow_visibility"]
            )
        )
    if "overflow_column_header_visibility" in value:
        import capo_quicksight.types.visibility

        out["OverflowColumnHeaderVisibility"] = (
            capo_quicksight.types.visibility._serialize_json(
                value["overflow_column_header_visibility"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PivotTablePaginatedReportOptions:
    out: PivotTablePaginatedReportOptions = {}  # type: ignore[typeddict-item]
    if data.get("VerticalOverflowVisibility") is not None:
        import capo_quicksight.types.visibility

        out["vertical_overflow_visibility"] = (
            capo_quicksight.types.visibility._deserialize_json(
                data["VerticalOverflowVisibility"]
            )
        )
    if data.get("OverflowColumnHeaderVisibility") is not None:
        import capo_quicksight.types.visibility

        out["overflow_column_header_visibility"] = (
            capo_quicksight.types.visibility._deserialize_json(
                data["OverflowColumnHeaderVisibility"]
            )
        )
    return out
