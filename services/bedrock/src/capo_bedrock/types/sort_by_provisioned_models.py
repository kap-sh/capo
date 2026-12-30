"""Generated from Smithy shape ``com.amazonaws.bedrock#SortByProvisionedModels``."""

from typing import Literal, TypeAlias

SortByProvisionedModels: TypeAlias = Literal["CreationTime",]


# --- restJson1 ser/de ---
def serialize_json(value: SortByProvisionedModels) -> str:
    return value
