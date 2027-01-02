"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunityOrigin``."""

from typing import Literal, TypeAlias, cast

"""<p>The origin of an opportunity. Valid values are <code>AWS Referral</code> and <code>Partner Referral</code>.</p>"""
OpportunityOrigin: TypeAlias = Literal[
    "AWS Referral",
    "Partner Referral",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OpportunityOrigin) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> OpportunityOrigin:
    return cast(OpportunityOrigin, data)
