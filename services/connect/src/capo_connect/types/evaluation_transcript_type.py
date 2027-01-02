"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationTranscriptType``."""

from typing import Literal, TypeAlias, cast

EvaluationTranscriptType: TypeAlias = Literal[
    "RAW",
    "REDACTED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> EvaluationTranscriptType:
    return cast(EvaluationTranscriptType, data)
