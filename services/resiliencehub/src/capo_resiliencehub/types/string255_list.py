"""Generated from Smithy shape ``com.amazonaws.resiliencehub#String255List``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.string255

String255List: TypeAlias = list["capo_resiliencehub.types.string255.String255"]


# --- restJson1 ser/de ---
def _serialize_json(value: String255List) -> list:
    return list(value)


def _deserialize_json(data: list) -> String255List:
    return [item for item in data if item is not None]
