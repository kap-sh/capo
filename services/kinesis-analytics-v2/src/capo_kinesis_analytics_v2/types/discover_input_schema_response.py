"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#DiscoverInputSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.parsed_input_records
    import capo_kinesis_analytics_v2.types.processed_input_records
    import capo_kinesis_analytics_v2.types.raw_input_records
    import capo_kinesis_analytics_v2.types.source_schema


class DiscoverInputSchemaResponse(TypedDict, closed=True):
    input_schema: NotRequired[
        "capo_kinesis_analytics_v2.types.source_schema.SourceSchema"
    ]
    """<p>The schema inferred from the streaming source. It identifies the format of the data in the streaming source and how each data element maps to corresponding columns in the in-application stream that you can create.</p>"""
    parsed_input_records: NotRequired[
        "capo_kinesis_analytics_v2.types.parsed_input_records.ParsedInputRecords"
    ]
    """<p>An array of elements, where each element corresponds to a row in a stream record (a stream record can have more than one row).</p>"""
    processed_input_records: NotRequired[
        "capo_kinesis_analytics_v2.types.processed_input_records.ProcessedInputRecords"
    ]
    """<p>The stream data that was modified by the processor specified in the <code>InputProcessingConfiguration</code> parameter.</p>"""
    raw_input_records: NotRequired[
        "capo_kinesis_analytics_v2.types.raw_input_records.RawInputRecords"
    ]
    """<p>The raw stream data that was sampled to infer the schema.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DiscoverInputSchemaResponse:
    out: DiscoverInputSchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("InputSchema") is not None:
        import capo_kinesis_analytics_v2.types.source_schema

        out["input_schema"] = (
            capo_kinesis_analytics_v2.types.source_schema._deserialize_aws_json_1_1(
                data["InputSchema"]
            )
        )
    if data.get("ParsedInputRecords") is not None:
        import capo_kinesis_analytics_v2.types.parsed_input_records

        out["parsed_input_records"] = (
            capo_kinesis_analytics_v2.types.parsed_input_records._deserialize_aws_json_1_1(
                data["ParsedInputRecords"]
            )
        )
    if data.get("ProcessedInputRecords") is not None:
        import capo_kinesis_analytics_v2.types.processed_input_records

        out["processed_input_records"] = (
            capo_kinesis_analytics_v2.types.processed_input_records._deserialize_aws_json_1_1(
                data["ProcessedInputRecords"]
            )
        )
    if data.get("RawInputRecords") is not None:
        import capo_kinesis_analytics_v2.types.raw_input_records

        out["raw_input_records"] = (
            capo_kinesis_analytics_v2.types.raw_input_records._deserialize_aws_json_1_1(
                data["RawInputRecords"]
            )
        )
    return out
