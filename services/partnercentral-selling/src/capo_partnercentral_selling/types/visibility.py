"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#Visibility``."""

from typing import Literal, TypeAlias, cast

"""<p>Controls how much of the AWS involvement in an opportunity the partner can see. Valid values are <code>Full</code> and <code>Limited</code>.</p>"""
Visibility: TypeAlias = Literal[
    "Full",
    "Limited",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Visibility) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> Visibility:
    return cast(Visibility, data)
