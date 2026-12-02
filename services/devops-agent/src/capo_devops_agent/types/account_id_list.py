"""Generated from Smithy shape ``com.amazonaws.devopsagent#AccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.aws_account_id

AccountIdList: TypeAlias = list["capo_devops_agent.types.aws_account_id.AwsAccountId"]


# --- restJson1 ser/de ---
def serialize_json(value: AccountIdList) -> list:
    return list(value)


def deserialize_json(data: list) -> AccountIdList:
    return [item for item in data if item is not None]
