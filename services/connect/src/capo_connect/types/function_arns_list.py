"""Generated from Smithy shape ``com.amazonaws.connect#FunctionArnsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.function_arn

FunctionArnsList: TypeAlias = list["capo_connect.types.function_arn.FunctionArn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FunctionArnsList:
    return [item for item in data if item is not None]
