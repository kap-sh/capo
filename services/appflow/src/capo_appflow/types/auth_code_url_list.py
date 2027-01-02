"""Generated from Smithy shape ``com.amazonaws.appflow#AuthCodeUrlList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.auth_code_url

AuthCodeUrlList: TypeAlias = list["capo_appflow.types.auth_code_url.AuthCodeUrl"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuthCodeUrlList:
    return [item for item in data if item is not None]
