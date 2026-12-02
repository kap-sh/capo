"""Generated from Smithy shape ``com.amazonaws.payments#DueStatus``."""

from typing import Literal, TypeAlias, cast

DueStatus: TypeAlias = Literal[
    "DUE",
    "PAST_DUE",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DueStatus) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> DueStatus:
    return cast(DueStatus, data)
