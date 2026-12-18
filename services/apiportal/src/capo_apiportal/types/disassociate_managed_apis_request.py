"""Generated from Smithy shape ``com.amazonaws.apiportal#DisassociateManagedApisRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.managed_api_id_list
    import capo_apiportal.types.product_id


class DisassociateManagedApisRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product to disassociate the Managed APIs from."""
    managed_api_ids: "capo_apiportal.types.managed_api_id_list.ManagedApiIdList"


# --- restJson1 ser/de ---
def serialize_json(value: DisassociateManagedApisRequest) -> dict:
    out: dict = {}
    import capo_apiportal.types.managed_api_id_list

    out["managedApiIds"] = capo_apiportal.types.managed_api_id_list.serialize_json(
        value["managed_api_ids"]
    )
    return out


def deserialize_json(data: dict) -> DisassociateManagedApisRequest:
    out: DisassociateManagedApisRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("managedApiIds") is not None:
        import capo_apiportal.types.managed_api_id_list

        out["managed_api_ids"] = (
            capo_apiportal.types.managed_api_id_list.deserialize_json(
                data["managedApiIds"]
            )
        )
    else:
        out["managed_api_ids"] = []
    return out
