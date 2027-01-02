"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ManagedThingAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.account_association_id
    import capo_iot_managed_integrations.types.managed_thing_association_status
    import capo_iot_managed_integrations.types.managed_thing_id


class ManagedThingAssociation(TypedDict, closed=True):
    managed_thing_id: NotRequired[
        "capo_iot_managed_integrations.types.managed_thing_id.ManagedThingId"
    ]
    """<p>The identifier of the managed thing in the association.</p>"""
    account_association_id: NotRequired[
        "capo_iot_managed_integrations.types.account_association_id.AccountAssociationId"
    ]
    """<p>The identifier of the account association in the association.</p>"""
    managed_thing_association_status: NotRequired[
        "capo_iot_managed_integrations.types.managed_thing_association_status.ManagedThingAssociationStatus"
    ]
    """<p>The status of the registration between the managed thing and the account association. Indicates whether the device is pre-associated or fully associated with the account association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ManagedThingAssociation:
    out: ManagedThingAssociation = {}  # type: ignore[typeddict-item]
    if data.get("ManagedThingId") is not None:
        out["managed_thing_id"] = data["ManagedThingId"]
    if data.get("AccountAssociationId") is not None:
        out["account_association_id"] = data["AccountAssociationId"]
    if data.get("ManagedThingAssociationStatus") is not None:
        import capo_iot_managed_integrations.types.managed_thing_association_status

        out["managed_thing_association_status"] = (
            capo_iot_managed_integrations.types.managed_thing_association_status._deserialize_json(
                data["ManagedThingAssociationStatus"]
            )
        )
    return out
