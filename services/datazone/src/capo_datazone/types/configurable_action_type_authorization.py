"""Generated from Smithy shape ``com.amazonaws.datazone#ConfigurableActionTypeAuthorization``."""

from typing import Literal, TypeAlias, cast

ConfigurableActionTypeAuthorization: TypeAlias = Literal[
    "IAM",
    "HTTPS",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ConfigurableActionTypeAuthorization:
    return cast(ConfigurableActionTypeAuthorization, data)
