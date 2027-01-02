"""Generated from Smithy shape ``com.amazonaws.lakeformation#SelectActionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.cell_filters
    import capo_lakeformation.types.column_names
    import capo_lakeformation.types.row_filter


class SelectActionDetails(TypedDict, closed=True):
    authorized_columns: NotRequired["capo_lakeformation.types.column_names.ColumnNames"]
    """<p>The columns the principal can access. Present only when access is limited to some columns.</p>"""
    row_filter: NotRequired["capo_lakeformation.types.row_filter.RowFilter"]
    """<p>The row filter that applies to the principal's access. Present only when access is limited to some rows.</p>"""
    cell_filters: NotRequired["capo_lakeformation.types.cell_filters.CellFilters"]
    """<p>The row filter that applies to each column. Present only when different row filters apply to different columns.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SelectActionDetails:
    out: SelectActionDetails = {}  # type: ignore[typeddict-item]
    if data.get("AuthorizedColumns") is not None:
        import capo_lakeformation.types.column_names

        out["authorized_columns"] = (
            capo_lakeformation.types.column_names._deserialize_json(
                data["AuthorizedColumns"]
            )
        )
    if data.get("RowFilter") is not None:
        import capo_lakeformation.types.row_filter

        out["row_filter"] = capo_lakeformation.types.row_filter._deserialize_json(
            data["RowFilter"]
        )
    if data.get("CellFilters") is not None:
        import capo_lakeformation.types.cell_filters

        out["cell_filters"] = capo_lakeformation.types.cell_filters._deserialize_json(
            data["CellFilters"]
        )
    return out
