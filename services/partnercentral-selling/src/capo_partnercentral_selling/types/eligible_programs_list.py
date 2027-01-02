"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EligibleProgramsList``."""

from typing import TypeAlias

EligibleProgramsList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EligibleProgramsList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> EligibleProgramsList:
    return [item for item in data if item is not None]
