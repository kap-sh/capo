"""Generated from Smithy shape ``com.amazonaws.acm#ThrottlingReasonList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.throttling_reason

ThrottlingReasonList: TypeAlias = list[
    "capo_acm.types.throttling_reason.ThrottlingReason"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ThrottlingReasonList:
    import capo_acm.types.throttling_reason

    out: ThrottlingReasonList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.throttling_reason._deserialize_aws_json_1_1(item))
    return out
