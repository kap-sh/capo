"""Generated from Smithy shape ``com.amazonaws.cloudcontrol#HooksProgressEvent``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudcontrol.types.hook_progress_event

HooksProgressEvent: TypeAlias = list[
    "capo_cloudcontrol.types.hook_progress_event.HookProgressEvent"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> HooksProgressEvent:
    import capo_cloudcontrol.types.hook_progress_event

    out: HooksProgressEvent = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudcontrol.types.hook_progress_event._deserialize_aws_json_1_0(item)
        )
    return out
