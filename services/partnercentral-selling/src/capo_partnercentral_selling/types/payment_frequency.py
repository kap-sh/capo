"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#PaymentFrequency``."""

from typing import Literal, TypeAlias, cast

"""<p>How often the customer pays the expected spend. Set this value to <code>Monthly</code>.</p>"""
PaymentFrequency: TypeAlias = Literal["Monthly",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PaymentFrequency) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> PaymentFrequency:
    return cast(PaymentFrequency, data)
