"""Generated from Smithy shape ``com.amazonaws.managedblockchain#CreateAccessorOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.accessor_billing_token_string
    import capo_managedblockchain.types.accessor_network_type
    import capo_managedblockchain.types.resource_id_string


class CreateAccessorOutput(TypedDict, closed=True):
    accessor_id: NotRequired[
        "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    ]
    """<p>The unique identifier of the accessor.</p>"""
    billing_token: NotRequired[
        "capo_managedblockchain.types.accessor_billing_token_string.AccessorBillingTokenString"
    ]
    """<p>The billing token is a property of the Accessor. Use this token to when making calls to the blockchain network. The billing token is used to track your accessor token for billing requests.</p>"""
    network_type: NotRequired[
        "capo_managedblockchain.types.accessor_network_type.AccessorNetworkType"
    ]
    """<p>The blockchain network that the accessor token is created for.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAccessorOutput:
    out: CreateAccessorOutput = {}  # type: ignore[typeddict-item]
    if data.get("AccessorId") is not None:
        out["accessor_id"] = data["AccessorId"]
    if data.get("BillingToken") is not None:
        out["billing_token"] = data["BillingToken"]
    if data.get("NetworkType") is not None:
        import capo_managedblockchain.types.accessor_network_type

        out["network_type"] = (
            capo_managedblockchain.types.accessor_network_type._deserialize_json(
                data["NetworkType"]
            )
        )
    return out
