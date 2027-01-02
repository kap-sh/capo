"""Generated from Smithy shape ``com.amazonaws.guardduty#ContentPolicyFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.content_policy_filter

ContentPolicyFilters: TypeAlias = list[
    "capo_guardduty.types.content_policy_filter.ContentPolicyFilter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContentPolicyFilters:
    import capo_guardduty.types.content_policy_filter

    out: ContentPolicyFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.content_policy_filter._deserialize_json(item))
    return out
