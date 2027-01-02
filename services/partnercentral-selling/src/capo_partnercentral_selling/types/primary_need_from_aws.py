"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#PrimaryNeedFromAws``."""

from typing import Literal, TypeAlias, cast

"""<p>A type of help that the partner needs from AWS on an opportunity.</p>"""
PrimaryNeedFromAws: TypeAlias = Literal[
    "Co-Sell - Architectural Validation",
    "Co-Sell - Business Presentation",
    "Co-Sell - Competitive Information",
    "Co-Sell - Pricing Assistance",
    "Co-Sell - Technical Consultation",
    "Co-Sell - Total Cost of Ownership Evaluation",
    "Co-Sell - Deal Support",
    "Co-Sell - Support for Public Tender / RFx",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PrimaryNeedFromAws) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> PrimaryNeedFromAws:
    return cast(PrimaryNeedFromAws, data)
