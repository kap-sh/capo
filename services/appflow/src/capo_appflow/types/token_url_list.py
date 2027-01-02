"""Generated from Smithy shape ``com.amazonaws.appflow#TokenUrlList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.token_url

TokenUrlList: TypeAlias = list["capo_appflow.types.token_url.TokenUrl"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TokenUrlList:
    return [item for item in data if item is not None]
