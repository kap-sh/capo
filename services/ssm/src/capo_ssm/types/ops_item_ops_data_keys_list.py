"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemOpsDataKeysList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.string

OpsItemOpsDataKeysList: TypeAlias = list["capo_ssm.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsItemOpsDataKeysList) -> list:
    return list(value)
