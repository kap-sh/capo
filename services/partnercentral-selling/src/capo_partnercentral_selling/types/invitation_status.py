"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#InvitationStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of an engagement invitation. <code>PENDING</code> means the receiver hasn't responded yet. <code>ACCEPTED</code> and <code>REJECTED</code> mean the receiver accepted or rejected the invitation. <code>EXPIRED</code> means the invitation expired before the receiver responded.</p>"""
InvitationStatus: TypeAlias = Literal[
    "ACCEPTED",
    "PENDING",
    "REJECTED",
    "EXPIRED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InvitationStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> InvitationStatus:
    return cast(InvitationStatus, data)
