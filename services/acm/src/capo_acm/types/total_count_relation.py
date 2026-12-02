"""Generated from Smithy shape ``com.amazonaws.acm#TotalCountRelation``."""

from typing import Literal, TypeAlias, cast

"""Whether a total count is exact or a lower bound. Values can be added; clients must accept values they do not know."""
TotalCountRelation: TypeAlias = Literal[
    "EXACT",
    "AT_LEAST",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: TotalCountRelation) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> TotalCountRelation:
    return cast(TotalCountRelation, data)
