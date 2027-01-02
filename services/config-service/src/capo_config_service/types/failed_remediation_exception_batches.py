"""Generated from Smithy shape ``com.amazonaws.configservice#FailedRemediationExceptionBatches``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.failed_remediation_exception_batch

FailedRemediationExceptionBatches: TypeAlias = list[
    "capo_config_service.types.failed_remediation_exception_batch.FailedRemediationExceptionBatch"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FailedRemediationExceptionBatches:
    import capo_config_service.types.failed_remediation_exception_batch

    out: FailedRemediationExceptionBatches = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.failed_remediation_exception_batch._deserialize_aws_json_1_1(
                item
            )
        )
    return out
