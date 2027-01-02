"""Generated from Smithy shape ``com.amazonaws.mediaconnect#BatchGetRouterOutputErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.batch_get_router_output_error

BatchGetRouterOutputErrorList: TypeAlias = list[
    "capo_mediaconnect.types.batch_get_router_output_error.BatchGetRouterOutputError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetRouterOutputErrorList:
    import capo_mediaconnect.types.batch_get_router_output_error

    out: BatchGetRouterOutputErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.batch_get_router_output_error._deserialize_json(
                item
            )
        )
    return out
