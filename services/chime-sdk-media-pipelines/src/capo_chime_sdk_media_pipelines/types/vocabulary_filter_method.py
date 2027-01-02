"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#VocabularyFilterMethod``."""

from typing import Literal, TypeAlias, cast

VocabularyFilterMethod: TypeAlias = Literal[
    "remove",
    "mask",
    "tag",
]


# --- restJson1 ser/de ---
def _serialize_json(value: VocabularyFilterMethod) -> str:
    return value


def _deserialize_json(data: str) -> VocabularyFilterMethod:
    return cast(VocabularyFilterMethod, data)
