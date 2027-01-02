"""Generated from Smithy shape ``com.amazonaws.codecatalyst#AccessTokenSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.access_token_summary

AccessTokenSummaries: TypeAlias = list[
    "capo_codecatalyst.types.access_token_summary.AccessTokenSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessTokenSummaries:
    import capo_codecatalyst.types.access_token_summary

    out: AccessTokenSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecatalyst.types.access_token_summary._deserialize_json(item))
    return out
