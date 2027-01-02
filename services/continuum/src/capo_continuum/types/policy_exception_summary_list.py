"""Generated from Smithy shape ``com.amazonaws.continuum#PolicyExceptionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.policy_exception_summary

PolicyExceptionSummaryList: TypeAlias = list[
    "capo_continuum.types.policy_exception_summary.PolicyExceptionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyExceptionSummaryList:
    import capo_continuum.types.policy_exception_summary

    out: PolicyExceptionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_continuum.types.policy_exception_summary._deserialize_json(item)
        )
    return out
