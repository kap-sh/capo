"""Generated from Smithy shape ``com.amazonaws.apiportal#ManagedApiIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.managed_api_id

ManagedApiIdList: TypeAlias = list["capo_apiportal.types.managed_api_id.ManagedApiId"]


# --- restJson1 ser/de ---
def _serialize_json(value: ManagedApiIdList) -> list:
    return list(value)
