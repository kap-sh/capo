"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfQueueTransition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.queue_transition

__listOfQueueTransition: TypeAlias = list[
    "capo_mediaconvert.types.queue_transition.QueueTransition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfQueueTransition:
    import capo_mediaconvert.types.queue_transition

    out: __listOfQueueTransition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.queue_transition._deserialize_json(item))
    return out
