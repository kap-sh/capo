"""Generated from Smithy shape ``com.amazonaws.dynamodb#ExportSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.export_arn
    import capo_dynamodb.types.export_status
    import capo_dynamodb.types.export_type


class ExportSummary(TypedDict, closed=True):
    export_arn: NotRequired["capo_dynamodb.types.export_arn.ExportArn"]
    """<p>The Amazon Resource Name (ARN) of the export.</p>"""
    export_status: NotRequired["capo_dynamodb.types.export_status.ExportStatus"]
    """<p>Export can be in one of the following states: IN_PROGRESS, COMPLETED, or FAILED.</p>"""
    export_type: NotRequired["capo_dynamodb.types.export_type.ExportType"]
    """<p>The type of export that was performed. Valid values are <code>FULL_EXPORT</code> or <code>INCREMENTAL_EXPORT</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ExportSummary:
    out: ExportSummary = {}  # type: ignore[typeddict-item]
    if data.get("ExportArn") is not None:
        out["export_arn"] = data["ExportArn"]
    if data.get("ExportStatus") is not None:
        import capo_dynamodb.types.export_status

        out["export_status"] = (
            capo_dynamodb.types.export_status._deserialize_aws_json_1_0(
                data["ExportStatus"]
            )
        )
    if data.get("ExportType") is not None:
        import capo_dynamodb.types.export_type

        out["export_type"] = capo_dynamodb.types.export_type._deserialize_aws_json_1_0(
            data["ExportType"]
        )
    return out
