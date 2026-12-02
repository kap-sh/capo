"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CustomerAccountFailureReason``."""

from typing import Literal, TypeAlias, cast

"""<p>The reason that a customer account needs your action.</p>"""
CustomerAccountFailureReason: TypeAlias = Literal[
    "DUPLICATE_CUSTOMER_MATCH",
    "PROCESSING_ERROR",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CustomerAccountFailureReason) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> CustomerAccountFailureReason:
    return cast(CustomerAccountFailureReason, data)
