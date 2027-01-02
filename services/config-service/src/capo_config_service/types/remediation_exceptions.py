"""Generated from Smithy shape ``com.amazonaws.configservice#RemediationExceptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.remediation_exception

RemediationExceptions: TypeAlias = list[
    "capo_config_service.types.remediation_exception.RemediationException"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RemediationExceptions:
    import capo_config_service.types.remediation_exception

    out: RemediationExceptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.remediation_exception._deserialize_aws_json_1_1(
                item
            )
        )
    return out
