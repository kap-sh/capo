"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterOutputArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_output_arn

RouterOutputArnList: TypeAlias = list[
    "capo_mediaconnect.types.router_output_arn.RouterOutputArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouterOutputArnList) -> list:
    return list(value)
