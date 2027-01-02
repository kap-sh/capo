"""Generated from Smithy shape ``com.amazonaws.kendra#SuggestionType``."""

from typing import Literal, TypeAlias

SuggestionType: TypeAlias = Literal[
    "QUERY",
    "DOCUMENT_ATTRIBUTES",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SuggestionType) -> str:
    return value
