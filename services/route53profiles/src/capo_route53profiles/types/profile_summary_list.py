"""Generated from Smithy shape ``com.amazonaws.route53profiles#ProfileSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53profiles.types.profile_summary

ProfileSummaryList: TypeAlias = list[
    "capo_route53profiles.types.profile_summary.ProfileSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileSummaryList:
    import capo_route53profiles.types.profile_summary

    out: ProfileSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_route53profiles.types.profile_summary._deserialize_json(item))
    return out
