"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ClosedLostReason``."""

from typing import Literal, TypeAlias, cast

"""<p>The reason that the partner gives for closing an opportunity as lost.</p>"""
ClosedLostReason: TypeAlias = Literal[
    "Customer Deficiency",
    "Delay / Cancellation of Project",
    "Legal / Tax / Regulatory",
    "Lost to Competitor - Google",
    "Lost to Competitor - Microsoft",
    "Lost to Competitor - SoftLayer",
    "Lost to Competitor - VMWare",
    "Lost to Competitor - Other",
    "No Opportunity",
    "On Premises Deployment",
    "Partner Gap",
    "Price",
    "Security / Compliance",
    "Technical Limitations",
    "Customer Experience",
    "Other",
    "People/Relationship/Governance",
    "Product/Technology",
    "Financial/Commercial",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ClosedLostReason) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ClosedLostReason:
    return cast(ClosedLostReason, data)
