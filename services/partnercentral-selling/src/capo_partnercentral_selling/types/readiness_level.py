"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ReadinessLevel``."""

from typing import Literal, TypeAlias, cast

"""<p>The readiness level of an engagement group, which indicates the recommended call to action for its leads.</p>"""
ReadinessLevel: TypeAlias = Literal[
    "SalesReady",
    "MarketingReady",
    "LowPotential",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReadinessLevel) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ReadinessLevel:
    return cast(ReadinessLevel, data)
