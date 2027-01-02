"""Generated from Smithy shape ``com.amazonaws.coda#GrantStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of a capability grant. A capability grant is created in <code>ACTIVE</code> or <code>FAILED</code> status after provisioning for its linked account completes. Until then, the grant is not returned.</p>"""
GrantStatus: TypeAlias = Literal[
    "ACTIVE",
    "FAILED",
    "INACTIVE",
    "REVOKED",
    "SUSPENDED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GrantStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> GrantStatus:
    return cast(GrantStatus, data)
