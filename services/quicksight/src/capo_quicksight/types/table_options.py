"""Generated from Smithy shape ``com.amazonaws.quicksight#TableOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.row_alternate_color_options
    import capo_quicksight.types.table_cell_style
    import capo_quicksight.types.table_orientation


class TableOptions(TypedDict, closed=True):
    orientation: NotRequired["capo_quicksight.types.table_orientation.TableOrientation"]
    """<p>The orientation (vertical, horizontal) for a table.</p>"""
    header_style: NotRequired["capo_quicksight.types.table_cell_style.TableCellStyle"]
    """<p>The table cell style of a table header.</p>"""
    cell_style: NotRequired["capo_quicksight.types.table_cell_style.TableCellStyle"]
    """<p>The table cell style of table cells.</p>"""
    row_alternate_color_options: NotRequired[
        "capo_quicksight.types.row_alternate_color_options.RowAlternateColorOptions"
    ]
    """<p>The row alternate color options (widget status, row alternate colors) for a table.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TableOptions) -> dict:
    out: dict = {}
    if "orientation" in value:
        import capo_quicksight.types.table_orientation

        out["Orientation"] = capo_quicksight.types.table_orientation._serialize_json(
            value["orientation"]
        )
    if "header_style" in value:
        import capo_quicksight.types.table_cell_style

        out["HeaderStyle"] = capo_quicksight.types.table_cell_style._serialize_json(
            value["header_style"]
        )
    if "cell_style" in value:
        import capo_quicksight.types.table_cell_style

        out["CellStyle"] = capo_quicksight.types.table_cell_style._serialize_json(
            value["cell_style"]
        )
    if "row_alternate_color_options" in value:
        import capo_quicksight.types.row_alternate_color_options

        out["RowAlternateColorOptions"] = (
            capo_quicksight.types.row_alternate_color_options._serialize_json(
                value["row_alternate_color_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TableOptions:
    out: TableOptions = {}  # type: ignore[typeddict-item]
    if data.get("Orientation") is not None:
        import capo_quicksight.types.table_orientation

        out["orientation"] = capo_quicksight.types.table_orientation._deserialize_json(
            data["Orientation"]
        )
    if data.get("HeaderStyle") is not None:
        import capo_quicksight.types.table_cell_style

        out["header_style"] = capo_quicksight.types.table_cell_style._deserialize_json(
            data["HeaderStyle"]
        )
    if data.get("CellStyle") is not None:
        import capo_quicksight.types.table_cell_style

        out["cell_style"] = capo_quicksight.types.table_cell_style._deserialize_json(
            data["CellStyle"]
        )
    if data.get("RowAlternateColorOptions") is not None:
        import capo_quicksight.types.row_alternate_color_options

        out["row_alternate_color_options"] = (
            capo_quicksight.types.row_alternate_color_options._deserialize_json(
                data["RowAlternateColorOptions"]
            )
        )
    return out
