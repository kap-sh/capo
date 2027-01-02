"""Generated from Smithy shape ``com.amazonaws.glacier#CSVOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.quote_fields
    import capo_glacier.types.string


class CSVOutput(TypedDict, closed=True):
    quote_fields: NotRequired["capo_glacier.types.quote_fields.QuoteFields"]
    """<p>A value that indicates whether all output fields should be contained within quotation marks.</p>"""
    quote_escape_character: NotRequired["capo_glacier.types.string.string"]
    """<p>A single character used for escaping the quotation-mark character inside an already escaped value.</p>"""
    record_delimiter: NotRequired["capo_glacier.types.string.string"]
    """<p>A value used to separate individual records from each other.</p>"""
    field_delimiter: NotRequired["capo_glacier.types.string.string"]
    """<p>A value used to separate individual fields from each other within a record.</p>"""
    quote_character: NotRequired["capo_glacier.types.string.string"]
    """<p>A value used as an escape character where the field delimiter is part of the value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CSVOutput) -> dict:
    out: dict = {}
    if "quote_fields" in value:
        import capo_glacier.types.quote_fields

        out["QuoteFields"] = capo_glacier.types.quote_fields._serialize_json(
            value["quote_fields"]
        )
    if "quote_escape_character" in value:
        out["QuoteEscapeCharacter"] = value["quote_escape_character"]
    if "record_delimiter" in value:
        out["RecordDelimiter"] = value["record_delimiter"]
    if "field_delimiter" in value:
        out["FieldDelimiter"] = value["field_delimiter"]
    if "quote_character" in value:
        out["QuoteCharacter"] = value["quote_character"]
    return out


def _deserialize_json(data: dict) -> CSVOutput:
    out: CSVOutput = {}  # type: ignore[typeddict-item]
    if data.get("QuoteFields") is not None:
        import capo_glacier.types.quote_fields

        out["quote_fields"] = capo_glacier.types.quote_fields._deserialize_json(
            data["QuoteFields"]
        )
    if data.get("QuoteEscapeCharacter") is not None:
        out["quote_escape_character"] = data["QuoteEscapeCharacter"]
    if data.get("RecordDelimiter") is not None:
        out["record_delimiter"] = data["RecordDelimiter"]
    if data.get("FieldDelimiter") is not None:
        out["field_delimiter"] = data["FieldDelimiter"]
    if data.get("QuoteCharacter") is not None:
        out["quote_character"] = data["QuoteCharacter"]
    return out
