"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterInputArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_input_arn

RouterInputArnList: TypeAlias = list[
    "capo_mediaconnect.types.router_input_arn.RouterInputArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouterInputArnList) -> list:
    return list(value)
