"""Generated from Smithy shape ``com.amazonaws.coda#DelegationDirection``."""

from typing import Literal, TypeAlias

"""<p>The direction of a delegation listing: delegations that you offered, or delegations that target your account.</p>"""
DelegationDirection: TypeAlias = Literal[
    "INCOMING",
    "OUTGOING",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DelegationDirection) -> str:
    return value
