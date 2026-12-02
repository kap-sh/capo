"""Generated from Smithy shape ``com.amazonaws.acm#IdentityIdentifierList``."""

from typing import TypeAlias

IdentityIdentifierList: TypeAlias = list["str"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: IdentityIdentifierList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> IdentityIdentifierList:
    return [item for item in data if item is not None]
