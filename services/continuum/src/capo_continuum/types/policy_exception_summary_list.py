"""Generated from Smithy shape ``com.amazonaws.continuum#PolicyExceptionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.policy_exception_summary

PolicyExceptionSummaryList: TypeAlias = list[
    "capo_continuum.types.policy_exception_summary.PolicyExceptionSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: PolicyExceptionSummaryList) -> list:
    import capo_continuum.types.policy_exception_summary

    out: list = []
    for item in value:
        out.append(capo_continuum.types.policy_exception_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> PolicyExceptionSummaryList:
    import capo_continuum.types.policy_exception_summary

    out: PolicyExceptionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.policy_exception_summary.deserialize_json(item))
    return out
