"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#AwsAccountIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.aws_account_id

AwsAccountIds: TypeAlias = list[
    "capo_global_accelerator.types.aws_account_id.AwsAccountId"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AwsAccountIds:
    return [item for item in data if item is not None]
