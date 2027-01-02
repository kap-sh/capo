"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#Row``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.row_data


class Row(TypedDict, closed=True):
    row_data: NotRequired["capo_iottwinmaker.types.row_data.RowData"]
    """<p>The data in a row of query results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Row:
    out: Row = {}  # type: ignore[typeddict-item]
    if data.get("rowData") is not None:
        import capo_iottwinmaker.types.row_data

        out["row_data"] = capo_iottwinmaker.types.row_data._deserialize_json(
            data["rowData"]
        )
    return out
