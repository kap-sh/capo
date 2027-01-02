"""Generated from Smithy shape ``com.amazonaws.configservice#FailedDeleteRemediationExceptionsBatches``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.failed_delete_remediation_exceptions_batch

FailedDeleteRemediationExceptionsBatches: TypeAlias = list[
    "capo_config_service.types.failed_delete_remediation_exceptions_batch.FailedDeleteRemediationExceptionsBatch"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FailedDeleteRemediationExceptionsBatches:
    import capo_config_service.types.failed_delete_remediation_exceptions_batch

    out: FailedDeleteRemediationExceptionsBatches = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.failed_delete_remediation_exceptions_batch._deserialize_aws_json_1_1(
                item
            )
        )
    return out
