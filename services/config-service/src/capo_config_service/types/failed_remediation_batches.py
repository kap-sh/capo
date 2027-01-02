"""Generated from Smithy shape ``com.amazonaws.configservice#FailedRemediationBatches``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.failed_remediation_batch

FailedRemediationBatches: TypeAlias = list[
    "capo_config_service.types.failed_remediation_batch.FailedRemediationBatch"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FailedRemediationBatches:
    import capo_config_service.types.failed_remediation_batch

    out: FailedRemediationBatches = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.failed_remediation_batch._deserialize_aws_json_1_1(
                item
            )
        )
    return out
