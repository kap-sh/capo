"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#RevenueModel``."""

from typing import Literal, TypeAlias, cast

"""<p>The payment type or procurement method that the customer uses to acquire the solution. You can specify <code>Contract</code>, <code>Pay-as-you-go</code>, or <code>Subscription</code>.</p>"""
RevenueModel: TypeAlias = Literal[
    "Contract",
    "Pay-as-you-go",
    "Subscription",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RevenueModel) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> RevenueModel:
    return cast(RevenueModel, data)
