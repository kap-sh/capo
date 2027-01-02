"""Generated from Smithy shape ``com.amazonaws.polly#ThrottlingReasonList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_polly.types.throttling_reason

ThrottlingReasonList: TypeAlias = list[
    "capo_polly.types.throttling_reason.ThrottlingReason"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThrottlingReasonList:
    import capo_polly.types.throttling_reason

    out: ThrottlingReasonList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_polly.types.throttling_reason._deserialize_json(item))
    return out
