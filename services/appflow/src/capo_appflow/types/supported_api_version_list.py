"""Generated from Smithy shape ``com.amazonaws.appflow#SupportedApiVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.supported_api_version

SupportedApiVersionList: TypeAlias = list[
    "capo_appflow.types.supported_api_version.SupportedApiVersion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SupportedApiVersionList:
    return [item for item in data if item is not None]
