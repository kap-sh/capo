"""Generated from Smithy shape ``com.amazonaws.dynamodb#ExportSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.export_summary

ExportSummaries: TypeAlias = list["capo_dynamodb.types.export_summary.ExportSummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ExportSummaries:
    import capo_dynamodb.types.export_summary

    out: ExportSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dynamodb.types.export_summary._deserialize_aws_json_1_0(item))
    return out
