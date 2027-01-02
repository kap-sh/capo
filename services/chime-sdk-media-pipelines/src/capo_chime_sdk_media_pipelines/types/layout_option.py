"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#LayoutOption``."""

from typing import Literal, TypeAlias, cast

LayoutOption: TypeAlias = Literal["GridView",]


# --- restJson1 ser/de ---
def _serialize_json(value: LayoutOption) -> str:
    return value


def _deserialize_json(data: str) -> LayoutOption:
    return cast(LayoutOption, data)
