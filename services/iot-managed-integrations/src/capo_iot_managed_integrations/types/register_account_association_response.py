"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#RegisterAccountAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.account_association_id
    import capo_iot_managed_integrations.types.device_discovery_id
    import capo_iot_managed_integrations.types.managed_thing_id


class RegisterAccountAssociationResponse(TypedDict, closed=True):
    account_association_id: NotRequired[
        "capo_iot_managed_integrations.types.account_association_id.AccountAssociationId"
    ]
    """<p>The identifier of the account association that was registered.</p>"""
    device_discovery_id: NotRequired[
        "capo_iot_managed_integrations.types.device_discovery_id.DeviceDiscoveryId"
    ]
    """<p>The identifier of the device discovery job associated with this registration.</p>"""
    managed_thing_id: NotRequired[
        "capo_iot_managed_integrations.types.managed_thing_id.ManagedThingId"
    ]
    """<p>The identifier of the managed thing that was registered with the account association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterAccountAssociationResponse:
    out: RegisterAccountAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccountAssociationId") is not None:
        out["account_association_id"] = data["AccountAssociationId"]
    if data.get("DeviceDiscoveryId") is not None:
        out["device_discovery_id"] = data["DeviceDiscoveryId"]
    if data.get("ManagedThingId") is not None:
        out["managed_thing_id"] = data["ManagedThingId"]
    return out
