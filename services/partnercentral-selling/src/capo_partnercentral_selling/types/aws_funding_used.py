"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsFundingUsed``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether a marketing development fund (MDF) funds the marketing activity. The value is <code>Yes</code> if an MDF funds the activity, or <code>No</code> if it doesn't.</p>"""
AwsFundingUsed: TypeAlias = Literal[
    "Yes",
    "No",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AwsFundingUsed) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> AwsFundingUsed:
    return cast(AwsFundingUsed, data)
