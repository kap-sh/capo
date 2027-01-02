"""Generated from Smithy shape ``com.amazonaws.ivs#StreamKeyArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.stream_key_arn

StreamKeyArnList: TypeAlias = list["capo_ivs.types.stream_key_arn.StreamKeyArn"]


# --- restJson1 ser/de ---
def _serialize_json(value: StreamKeyArnList) -> list:
    return list(value)
