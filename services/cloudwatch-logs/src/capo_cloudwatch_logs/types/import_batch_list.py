"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ImportBatchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.import_batch

ImportBatchList: TypeAlias = list["capo_cloudwatch_logs.types.import_batch.ImportBatch"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImportBatchList:
    import capo_cloudwatch_logs.types.import_batch

    out: ImportBatchList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.import_batch._deserialize_aws_json_1_1(item)
        )
    return out
