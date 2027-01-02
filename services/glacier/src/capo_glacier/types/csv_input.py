"""Generated from Smithy shape ``com.amazonaws.glacier#CSVInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.file_header_info
    import capo_glacier.types.string


class CSVInput(TypedDict, closed=True):
    file_header_info: NotRequired["capo_glacier.types.file_header_info.FileHeaderInfo"]
    """<p>Describes the first line of input. Valid values are <code>None</code>, <code>Ignore</code>, and <code>Use</code>.</p>"""
    comments: NotRequired["capo_glacier.types.string.string"]
    """<p>A single character used to indicate that a row should be ignored when the character is present at the start of that row.</p>"""
    quote_escape_character: NotRequired["capo_glacier.types.string.string"]
    """<p>A single character used for escaping the quotation-mark character inside an already escaped value.</p>"""
    record_delimiter: NotRequired["capo_glacier.types.string.string"]
    """<p>A value used to separate individual records from each other.</p>"""
    field_delimiter: NotRequired["capo_glacier.types.string.string"]
    """<p>A value used to separate individual fields from each other within a record.</p>"""
    quote_character: NotRequired["capo_glacier.types.string.string"]
    """<p>A value used as an escape character where the field delimiter is part of the value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CSVInput) -> dict:
    out: dict = {}
    if "file_header_info" in value:
        import capo_glacier.types.file_header_info

        out["FileHeaderInfo"] = capo_glacier.types.file_header_info._serialize_json(
            value["file_header_info"]
        )
    if "comments" in value:
        out["Comments"] = value["comments"]
    if "quote_escape_character" in value:
        out["QuoteEscapeCharacter"] = value["quote_escape_character"]
    if "record_delimiter" in value:
        out["RecordDelimiter"] = value["record_delimiter"]
    if "field_delimiter" in value:
        out["FieldDelimiter"] = value["field_delimiter"]
    if "quote_character" in value:
        out["QuoteCharacter"] = value["quote_character"]
    return out


def _deserialize_json(data: dict) -> CSVInput:
    out: CSVInput = {}  # type: ignore[typeddict-item]
    if data.get("FileHeaderInfo") is not None:
        import capo_glacier.types.file_header_info

        out["file_header_info"] = capo_glacier.types.file_header_info._deserialize_json(
            data["FileHeaderInfo"]
        )
    if data.get("Comments") is not None:
        out["comments"] = data["Comments"]
    if data.get("QuoteEscapeCharacter") is not None:
        out["quote_escape_character"] = data["QuoteEscapeCharacter"]
    if data.get("RecordDelimiter") is not None:
        out["record_delimiter"] = data["RecordDelimiter"]
    if data.get("FieldDelimiter") is not None:
        out["field_delimiter"] = data["FieldDelimiter"]
    if data.get("QuoteCharacter") is not None:
        out["quote_character"] = data["QuoteCharacter"]
    return out
