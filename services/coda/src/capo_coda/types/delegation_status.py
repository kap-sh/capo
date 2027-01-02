"""Generated from Smithy shape ``com.amazonaws.coda#DelegationStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of a delegation.</p>"""
DelegationStatus: TypeAlias = Literal[
    "REQUESTED",
    "REJECTED",
    "CANCELLED",
    "ACCEPTED",
    "REQUEST_EXPIRED",
    "EXPIRED",
    "REVOKED",
    "SUSPENDED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DelegationStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> DelegationStatus:
    return cast(DelegationStatus, data)
