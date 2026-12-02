"""Generated from Smithy shape ``com.amazonaws.acm#SubjectAlternativeNameList``."""

from typing import TypeAlias

SubjectAlternativeNameList: TypeAlias = list["str"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SubjectAlternativeNameList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> SubjectAlternativeNameList:
    return [item for item in data if item is not None]
