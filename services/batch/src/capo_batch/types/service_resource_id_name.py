"""Generated from Smithy shape ``com.amazonaws.batch#ServiceResourceIdName``."""

from typing import Literal, TypeAlias, cast

ServiceResourceIdName: TypeAlias = Literal["TrainingJobArn",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ServiceResourceIdName:
    return cast(ServiceResourceIdName, data)
