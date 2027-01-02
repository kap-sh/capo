"""Generated from Smithy shape ``com.amazonaws.athena#NotebookType``."""

from typing import Literal, TypeAlias, cast

NotebookType: TypeAlias = Literal["IPYNB",]


# --- restJson1 ser/de ---
def _serialize_json(value: NotebookType) -> str:
    return value


def _deserialize_json(data: str) -> NotebookType:
    return cast(NotebookType, data)
