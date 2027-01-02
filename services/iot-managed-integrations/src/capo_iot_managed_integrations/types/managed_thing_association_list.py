"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ManagedThingAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.managed_thing_association

ManagedThingAssociationList: TypeAlias = list[
    "capo_iot_managed_integrations.types.managed_thing_association.ManagedThingAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ManagedThingAssociationList:
    import capo_iot_managed_integrations.types.managed_thing_association

    out: ManagedThingAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.managed_thing_association._deserialize_json(
                item
            )
        )
    return out
