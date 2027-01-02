"""Generated from Smithy shape ``com.amazonaws.apiportal#DeleteManagedApiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.managed_api_id


class DeleteManagedApiRequest(TypedDict, closed=True):
    managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId"
    """The identifier of the Managed API."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteManagedApiRequest) -> dict:
    out: dict = {}
    return out
