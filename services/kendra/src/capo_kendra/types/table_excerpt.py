"""Generated from Smithy shape ``com.amazonaws.kendra#TableExcerpt``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.integer
    import capo_kendra.types.table_row_list


class TableExcerpt(TypedDict, closed=True):
    rows: NotRequired["capo_kendra.types.table_row_list.TableRowList"]
    """<p>A list of rows in the table excerpt.</p>"""
    total_number_of_rows: NotRequired["capo_kendra.types.integer.Integer"]
    """<p>A count of the number of rows in the original table within the document.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TableExcerpt:
    out: TableExcerpt = {}  # type: ignore[typeddict-item]
    if data.get("Rows") is not None:
        import capo_kendra.types.table_row_list

        out["rows"] = capo_kendra.types.table_row_list._deserialize_aws_json_1_1(
            data["Rows"]
        )
    if data.get("TotalNumberOfRows") is not None:
        out["total_number_of_rows"] = data["TotalNumberOfRows"]
    return out
