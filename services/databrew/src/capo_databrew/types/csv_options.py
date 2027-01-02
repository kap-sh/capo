"""Generated from Smithy shape ``com.amazonaws.databrew#CsvOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.delimiter
    import capo_databrew.types.header_row


class CsvOptions(TypedDict, closed=True):
    delimiter: NotRequired["capo_databrew.types.delimiter.Delimiter"]
    """<p>A single character that specifies the delimiter being used in the CSV file.</p>"""
    header_row: NotRequired["capo_databrew.types.header_row.HeaderRow"]
    """<p>A variable that specifies whether the first row in the file is parsed as the header. If this value is false, column names are auto-generated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CsvOptions) -> dict:
    out: dict = {}
    if "delimiter" in value:
        out["Delimiter"] = value["delimiter"]
    if "header_row" in value:
        out["HeaderRow"] = value["header_row"]
    return out


def _deserialize_json(data: dict) -> CsvOptions:
    out: CsvOptions = {}  # type: ignore[typeddict-item]
    if data.get("Delimiter") is not None:
        out["delimiter"] = data["Delimiter"]
    if data.get("HeaderRow") is not None:
        out["header_row"] = data["HeaderRow"]
    return out
