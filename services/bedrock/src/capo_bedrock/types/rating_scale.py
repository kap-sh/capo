"""Generated from Smithy shape ``com.amazonaws.bedrock#RatingScale``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.rating_scale_item

RatingScale: TypeAlias = list["capo_bedrock.types.rating_scale_item.RatingScaleItem"]


# --- restJson1 ser/de ---
def _serialize_json(value: RatingScale) -> list:
    import capo_bedrock.types.rating_scale_item

    out: list = []
    for item in value:
        out.append(capo_bedrock.types.rating_scale_item._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RatingScale:
    import capo_bedrock.types.rating_scale_item

    out: RatingScale = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.rating_scale_item._deserialize_json(item))
    return out
