"""Generated from Smithy shape ``com.amazonaws.glue#UpdateCsvClassifierRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.csv_column_delimiter
    import capo_glue.types.csv_header
    import capo_glue.types.csv_header_option
    import capo_glue.types.csv_quote_symbol
    import capo_glue.types.csv_serde_option
    import capo_glue.types.custom_datatypes
    import capo_glue.types.name_string
    import capo_glue.types.nullable_boolean


class UpdateCsvClassifierRequest(TypedDict, closed=True):
    name: "capo_glue.types.name_string.NameString"
    """<p>The name of the classifier.</p>"""
    delimiter: NotRequired["capo_glue.types.csv_column_delimiter.CsvColumnDelimiter"]
    """<p>A custom symbol to denote what separates each column entry in the row.</p>"""
    quote_symbol: NotRequired["capo_glue.types.csv_quote_symbol.CsvQuoteSymbol"]
    """<p>A custom symbol to denote what combines content into a single column value. It must be different from the column delimiter.</p>"""
    contains_header: NotRequired["capo_glue.types.csv_header_option.CsvHeaderOption"]
    """<p>Indicates whether the CSV file contains a header.</p>"""
    header: NotRequired["capo_glue.types.csv_header.CsvHeader"]
    """<p>A list of strings representing column names.</p>"""
    disable_value_trimming: NotRequired[
        "capo_glue.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Specifies not to trim values before identifying the type of column values. The default value is true.</p>"""
    allow_single_column: NotRequired["capo_glue.types.nullable_boolean.NullableBoolean"]
    """<p>Enables the processing of files that contain only one column.</p>"""
    custom_datatype_configured: NotRequired[
        "capo_glue.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Specifies the configuration of custom datatypes.</p>"""
    custom_datatypes: NotRequired["capo_glue.types.custom_datatypes.CustomDatatypes"]
    """<p>Specifies a list of supported custom datatypes.</p>"""
    serde: NotRequired["capo_glue.types.csv_serde_option.CsvSerdeOption"]
    """<p>Sets the SerDe for processing CSV in the classifier, which will be applied in the Data Catalog. Valid values are <code>OpenCSVSerDe</code>, <code>LazySimpleSerDe</code>, and <code>None</code>. You can specify the <code>None</code> value when you want the crawler to do the detection.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateCsvClassifierRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "delimiter" in value:
        out["Delimiter"] = value["delimiter"]
    if "quote_symbol" in value:
        out["QuoteSymbol"] = value["quote_symbol"]
    if "contains_header" in value:
        import capo_glue.types.csv_header_option

        out["ContainsHeader"] = (
            capo_glue.types.csv_header_option._serialize_aws_json_1_1(
                value["contains_header"]
            )
        )
    if "header" in value:
        import capo_glue.types.csv_header

        out["Header"] = capo_glue.types.csv_header._serialize_aws_json_1_1(
            value["header"]
        )
    if "disable_value_trimming" in value:
        out["DisableValueTrimming"] = value["disable_value_trimming"]
    if "allow_single_column" in value:
        out["AllowSingleColumn"] = value["allow_single_column"]
    if "custom_datatype_configured" in value:
        out["CustomDatatypeConfigured"] = value["custom_datatype_configured"]
    if "custom_datatypes" in value:
        import capo_glue.types.custom_datatypes

        out["CustomDatatypes"] = (
            capo_glue.types.custom_datatypes._serialize_aws_json_1_1(
                value["custom_datatypes"]
            )
        )
    if "serde" in value:
        import capo_glue.types.csv_serde_option

        out["Serde"] = capo_glue.types.csv_serde_option._serialize_aws_json_1_1(
            value["serde"]
        )
    return out
