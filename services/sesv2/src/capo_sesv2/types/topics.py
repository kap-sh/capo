"""Generated from Smithy shape ``com.amazonaws.sesv2#Topics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.topic

Topics: TypeAlias = list["capo_sesv2.types.topic.Topic"]


# --- restJson1 ser/de ---
def _serialize_json(value: Topics) -> list:
    import capo_sesv2.types.topic

    out: list = []
    for item in value:
        out.append(capo_sesv2.types.topic._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Topics:
    import capo_sesv2.types.topic

    out: Topics = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.topic._deserialize_json(item))
    return out
