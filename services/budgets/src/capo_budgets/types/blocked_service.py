"""Generated from Smithy shape ``com.amazonaws.budgets#BlockedService``."""

from typing import Literal, TypeAlias, cast

BlockedService: TypeAlias = Literal["BEDROCK",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BlockedService) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> BlockedService:
    return cast(BlockedService, data)
