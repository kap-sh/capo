"""Generated from Smithy shape ``com.amazonaws.apiportal#AssociateManagedApisRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.managed_api_id_list
    import capo_apiportal.types.product_id


class AssociateManagedApisRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product to associate the Managed APIs with."""
    managed_api_ids: "capo_apiportal.types.managed_api_id_list.ManagedApiIdList"


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateManagedApisRequest) -> dict:
    out: dict = {}
    import capo_apiportal.types.managed_api_id_list

    out["managedApiIds"] = capo_apiportal.types.managed_api_id_list._serialize_json(
        value["managed_api_ids"]
    )
    return out
