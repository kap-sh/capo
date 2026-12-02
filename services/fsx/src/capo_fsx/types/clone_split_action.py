"""Generated from Smithy shape ``com.amazonaws.fsx#CloneSplitAction``."""

from typing import Literal, TypeAlias, cast

CloneSplitAction: TypeAlias = Literal["START",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CloneSplitAction) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> CloneSplitAction:
    return cast(CloneSplitAction, data)
