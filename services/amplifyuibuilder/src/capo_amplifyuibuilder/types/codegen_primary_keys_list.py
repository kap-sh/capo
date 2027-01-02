"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CodegenPrimaryKeysList``."""

from typing import TypeAlias

CodegenPrimaryKeysList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: CodegenPrimaryKeysList) -> list:
    return list(value)


def _deserialize_json(data: list) -> CodegenPrimaryKeysList:
    return [item for item in data if item is not None]
