"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EligibleProgramList``."""

from typing import TypeAlias

EligibleProgramList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EligibleProgramList) -> list:
    return list(value)


def deserialize_aws_json_1_0(data: list) -> EligibleProgramList:
    return [item for item in data if item is not None]
