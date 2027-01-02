"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#InputSchemaUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.record_columns
    import capo_kinesis_analytics_v2.types.record_encoding
    import capo_kinesis_analytics_v2.types.record_format


class InputSchemaUpdate(TypedDict, closed=True):
    record_format_update: NotRequired[
        "capo_kinesis_analytics_v2.types.record_format.RecordFormat"
    ]
    """<p>Specifies the format of the records on the streaming source.</p>"""
    record_encoding_update: NotRequired[
        "capo_kinesis_analytics_v2.types.record_encoding.RecordEncoding"
    ]
    """<p>Specifies the encoding of the records in the streaming source; for example, UTF-8.</p>"""
    record_column_updates: NotRequired[
        "capo_kinesis_analytics_v2.types.record_columns.RecordColumns"
    ]
    """<p>A list of <code>RecordColumn</code> objects. Each object describes the mapping of the streaming source element to the corresponding column in the in-application stream.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputSchemaUpdate) -> dict:
    out: dict = {}
    if "record_format_update" in value:
        import capo_kinesis_analytics_v2.types.record_format

        out["RecordFormatUpdate"] = (
            capo_kinesis_analytics_v2.types.record_format._serialize_aws_json_1_1(
                value["record_format_update"]
            )
        )
    if "record_encoding_update" in value:
        out["RecordEncodingUpdate"] = value["record_encoding_update"]
    if "record_column_updates" in value:
        import capo_kinesis_analytics_v2.types.record_columns

        out["RecordColumnUpdates"] = (
            capo_kinesis_analytics_v2.types.record_columns._serialize_aws_json_1_1(
                value["record_column_updates"]
            )
        )
    return out
