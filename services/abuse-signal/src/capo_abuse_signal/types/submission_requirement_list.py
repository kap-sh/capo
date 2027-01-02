"""Generated from Smithy shape ``com.amazonaws.abusesignal#SubmissionRequirementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_abuse_signal.types.submission_requirement

SubmissionRequirementList: TypeAlias = list[
    "capo_abuse_signal.types.submission_requirement.SubmissionRequirement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubmissionRequirementList:
    import capo_abuse_signal.types.submission_requirement

    out: SubmissionRequirementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_abuse_signal.types.submission_requirement._deserialize_json(item)
        )
    return out
