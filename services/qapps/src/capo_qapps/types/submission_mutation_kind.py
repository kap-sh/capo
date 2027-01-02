"""Generated from Smithy shape ``com.amazonaws.qapps#SubmissionMutationKind``."""

from typing import Literal, TypeAlias

SubmissionMutationKind: TypeAlias = Literal[
    "edit",
    "delete",
    "add",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubmissionMutationKind) -> str:
    return value
