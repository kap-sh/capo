"""Generated from Smithy shape ``com.amazonaws.mq#__listOfResourceShareError``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mq.types.resource_share_error

__listOfResourceShareError: TypeAlias = list[
    "capo_mq.types.resource_share_error.ResourceShareError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfResourceShareError:
    import capo_mq.types.resource_share_error

    out: __listOfResourceShareError = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mq.types.resource_share_error._deserialize_json(item))
    return out
