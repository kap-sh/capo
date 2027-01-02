"""Generated from Smithy shape ``com.amazonaws.mpa#PolicyVersions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.policy_version_summary

PolicyVersions: TypeAlias = list[
    "capo_mpa.types.policy_version_summary.PolicyVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyVersions:
    import capo_mpa.types.policy_version_summary

    out: PolicyVersions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mpa.types.policy_version_summary._deserialize_json(item))
    return out
