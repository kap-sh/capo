"""Generated from Smithy shape ``com.amazonaws.mturk#QualificationRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mturk.types.qualification_request

QualificationRequestList: TypeAlias = list[
    "capo_mturk.types.qualification_request.QualificationRequest"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> QualificationRequestList:
    import capo_mturk.types.qualification_request

    out: QualificationRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mturk.types.qualification_request._deserialize_aws_json_1_1(item)
        )
    return out
