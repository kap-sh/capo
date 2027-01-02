"""Generated from Smithy shape ``com.amazonaws.kendra#TableRow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.table_cell_list


class TableRow(TypedDict, closed=True):
    cells: NotRequired["capo_kendra.types.table_cell_list.TableCellList"]
    """<p>A list of table cells in a row.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TableRow:
    out: TableRow = {}  # type: ignore[typeddict-item]
    if data.get("Cells") is not None:
        import capo_kendra.types.table_cell_list

        out["cells"] = capo_kendra.types.table_cell_list._deserialize_aws_json_1_1(
            data["Cells"]
        )
    return out
