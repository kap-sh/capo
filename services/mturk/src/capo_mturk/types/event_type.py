"""Generated from Smithy shape ``com.amazonaws.mturk#EventType``."""

from typing import Literal, TypeAlias

EventType: TypeAlias = Literal[
    "AssignmentAccepted",
    "AssignmentAbandoned",
    "AssignmentReturned",
    "AssignmentSubmitted",
    "AssignmentRejected",
    "AssignmentApproved",
    "HITCreated",
    "HITExpired",
    "HITReviewable",
    "HITExtended",
    "HITDisposed",
    "Ping",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventType) -> str:
    return value
