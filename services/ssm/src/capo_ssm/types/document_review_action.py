"""Generated from Smithy shape ``com.amazonaws.ssm#DocumentReviewAction``."""

from typing import Literal, TypeAlias

DocumentReviewAction: TypeAlias = Literal[
    "SendForReview",
    "UpdateReview",
    "Approve",
    "Reject",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DocumentReviewAction) -> str:
    return value
