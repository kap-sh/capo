"""Generated from Smithy shape ``com.amazonaws.supportauthz#ActionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_supportauthz.types.action_summary

ActionSummaries: TypeAlias = list[
    "capo_supportauthz.types.action_summary.ActionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActionSummaries:
    import capo_supportauthz.types.action_summary

    out: ActionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_supportauthz.types.action_summary._deserialize_json(item))
    return out
