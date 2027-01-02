"""Generated from Smithy shape ``com.amazonaws.kendra#SuggestionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.suggestion

SuggestionList: TypeAlias = list["capo_kendra.types.suggestion.Suggestion"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SuggestionList:
    import capo_kendra.types.suggestion

    out: SuggestionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.suggestion._deserialize_aws_json_1_1(item))
    return out
