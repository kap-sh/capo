"""Generated from Smithy shape ``com.amazonaws.coda#CapabilityType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a capability: <code>DELEGATION_AND_ACCESS</code>, which provisions an IAM role, or <code>DELEGATION_ONLY</code>, which does not.</p>"""
CapabilityType: TypeAlias = Literal[
    "DELEGATION_AND_ACCESS",
    "DELEGATION_ONLY",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CapabilityType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> CapabilityType:
    return cast(CapabilityType, data)
