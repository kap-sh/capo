"""Generated from Smithy shape ``com.amazonaws.datazone#ProjectProfileAction``."""

from typing import Literal, TypeAlias, cast

ProjectProfileAction: TypeAlias = Literal["DISASSOCIATE",]


# --- restJson1 ser/de ---
def serialize_json(value: ProjectProfileAction) -> str:
    return value


def deserialize_json(data: str) -> ProjectProfileAction:
    return cast(ProjectProfileAction, data)
