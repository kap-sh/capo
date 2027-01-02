"""Generated from Smithy shape ``com.amazonaws.apiportal#GetManagedApiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.managed_api_id


class GetManagedApiRequest(TypedDict, closed=True):
    managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId"
    """The identifier of the Managed API."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetManagedApiRequest) -> dict:
    out: dict = {}
    return out
