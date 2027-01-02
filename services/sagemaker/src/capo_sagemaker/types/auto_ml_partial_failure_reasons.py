"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLPartialFailureReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_partial_failure_reason

AutoMLPartialFailureReasons: TypeAlias = list[
    "capo_sagemaker.types.auto_ml_partial_failure_reason.AutoMLPartialFailureReason"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AutoMLPartialFailureReasons:
    import capo_sagemaker.types.auto_ml_partial_failure_reason

    out: AutoMLPartialFailureReasons = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.auto_ml_partial_failure_reason._deserialize_aws_json_1_1(
                item
            )
        )
    return out
