"""Generated from Smithy shape ``com.amazonaws.apprunner#OperationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apprunner.types.operation_summary

OperationSummaryList: TypeAlias = list[
    "capo_apprunner.types.operation_summary.OperationSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> OperationSummaryList:
    import capo_apprunner.types.operation_summary

    out: OperationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_apprunner.types.operation_summary._deserialize_aws_json_1_0(item)
        )
    return out
