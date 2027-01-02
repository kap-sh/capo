"""Generated from Smithy shape ``com.amazonaws.kendra#SuggestionTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.suggestion_type

SuggestionTypes: TypeAlias = list["capo_kendra.types.suggestion_type.SuggestionType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SuggestionTypes) -> list:
    import capo_kendra.types.suggestion_type

    out: list = []
    for item in value:
        out.append(capo_kendra.types.suggestion_type._serialize_aws_json_1_1(item))
    return out
