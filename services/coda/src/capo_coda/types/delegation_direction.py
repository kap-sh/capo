"""Generated from Smithy shape ``com.amazonaws.coda#DelegationDirection``."""

from typing import Literal, TypeAlias, cast

"""<p>The direction of a delegation listing: delegations that you offered, or delegations that target your account.</p>"""
DelegationDirection: TypeAlias = Literal[
    "INCOMING",
    "OUTGOING",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DelegationDirection) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> DelegationDirection:
    return cast(DelegationDirection, data)
