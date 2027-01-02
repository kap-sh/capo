"""Generated from Smithy shape ``com.amazonaws.lambda#ResponseStreamingInvocationType``."""

from typing import Literal, TypeAlias

ResponseStreamingInvocationType: TypeAlias = Literal[
    "RequestResponse",
    "DryRun",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResponseStreamingInvocationType) -> str:
    return value
