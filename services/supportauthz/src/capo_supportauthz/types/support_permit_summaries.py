"""Generated from Smithy shape ``com.amazonaws.supportauthz#SupportPermitSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_supportauthz.types.support_permit_summary

SupportPermitSummaries: TypeAlias = list[
    "capo_supportauthz.types.support_permit_summary.SupportPermitSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SupportPermitSummaries:
    import capo_supportauthz.types.support_permit_summary

    out: SupportPermitSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_supportauthz.types.support_permit_summary._deserialize_json(item)
        )
    return out
