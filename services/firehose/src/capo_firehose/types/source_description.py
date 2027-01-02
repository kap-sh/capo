"""Generated from Smithy shape ``com.amazonaws.firehose#SourceDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.database_source_description
    import capo_firehose.types.direct_put_source_description
    import capo_firehose.types.kinesis_stream_source_description
    import capo_firehose.types.msk_source_description


class SourceDescription(TypedDict, closed=True):
    direct_put_source_description: NotRequired[
        "capo_firehose.types.direct_put_source_description.DirectPutSourceDescription"
    ]
    """<p>Details about Direct PUT used as the source for a Firehose stream. </p>"""
    kinesis_stream_source_description: NotRequired[
        "capo_firehose.types.kinesis_stream_source_description.KinesisStreamSourceDescription"
    ]
    """<p>The <a>KinesisStreamSourceDescription</a> value for the source Kinesis data stream.</p>"""
    msk_source_description: NotRequired[
        "capo_firehose.types.msk_source_description.MSKSourceDescription"
    ]
    """<p>The configuration description for the Amazon MSK cluster to be used as the source for a delivery stream.</p>"""
    database_source_description: NotRequired[
        "capo_firehose.types.database_source_description.DatabaseSourceDescription"
    ]
    """<p>Details about a database used as the source for a Firehose stream.</p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SourceDescription:
    out: SourceDescription = {}  # type: ignore[typeddict-item]
    if data.get("DirectPutSourceDescription") is not None:
        import capo_firehose.types.direct_put_source_description

        out["direct_put_source_description"] = (
            capo_firehose.types.direct_put_source_description._deserialize_aws_json_1_1(
                data["DirectPutSourceDescription"]
            )
        )
    if data.get("KinesisStreamSourceDescription") is not None:
        import capo_firehose.types.kinesis_stream_source_description

        out["kinesis_stream_source_description"] = (
            capo_firehose.types.kinesis_stream_source_description._deserialize_aws_json_1_1(
                data["KinesisStreamSourceDescription"]
            )
        )
    if data.get("MSKSourceDescription") is not None:
        import capo_firehose.types.msk_source_description

        out["msk_source_description"] = (
            capo_firehose.types.msk_source_description._deserialize_aws_json_1_1(
                data["MSKSourceDescription"]
            )
        )
    if data.get("DatabaseSourceDescription") is not None:
        import capo_firehose.types.database_source_description

        out["database_source_description"] = (
            capo_firehose.types.database_source_description._deserialize_aws_json_1_1(
                data["DatabaseSourceDescription"]
            )
        )
    return out
