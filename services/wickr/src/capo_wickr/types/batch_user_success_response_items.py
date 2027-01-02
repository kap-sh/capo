"""Generated from Smithy shape ``com.amazonaws.wickr#BatchUserSuccessResponseItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.batch_user_success_response_item

BatchUserSuccessResponseItems: TypeAlias = list[
    "capo_wickr.types.batch_user_success_response_item.BatchUserSuccessResponseItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchUserSuccessResponseItems:
    import capo_wickr.types.batch_user_success_response_item

    out: BatchUserSuccessResponseItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wickr.types.batch_user_success_response_item._deserialize_json(item)
        )
    return out
