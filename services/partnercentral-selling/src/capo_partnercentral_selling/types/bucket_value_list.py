"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BucketValueList``."""

from typing import TypeAlias

BucketValueList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BucketValueList) -> list:
    return list(value)


def deserialize_aws_json_1_0(data: list) -> BucketValueList:
    return [item for item in data if item is not None]
