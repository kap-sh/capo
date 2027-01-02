"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AccessPolicySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.access_policy_summary

AccessPolicySummaries: TypeAlias = list[
    "capo_iotsitewise.types.access_policy_summary.AccessPolicySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessPolicySummaries:
    import capo_iotsitewise.types.access_policy_summary

    out: AccessPolicySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.access_policy_summary._deserialize_json(item))
    return out
