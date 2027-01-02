"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#Suggestions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.suggestion_match

Suggestions: TypeAlias = list[
    "capo_cloudsearch_domain.types.suggestion_match.SuggestionMatch"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Suggestions:
    import capo_cloudsearch_domain.types.suggestion_match

    out: Suggestions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudsearch_domain.types.suggestion_match._deserialize_json(item)
        )
    return out
