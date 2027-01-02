"""Generated from Smithy shape ``com.amazonaws.qapps#SubmissionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.submission

SubmissionList: TypeAlias = list["capo_qapps.types.submission.Submission"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubmissionList:
    import capo_qapps.types.submission

    out: SubmissionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qapps.types.submission._deserialize_json(item))
    return out
