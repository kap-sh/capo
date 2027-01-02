"""Generated from Smithy shape ``com.amazonaws.appintegrations#EventIntegrationAssociationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.event_integration_association

EventIntegrationAssociationsList: TypeAlias = list[
    "capo_appintegrations.types.event_integration_association.EventIntegrationAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EventIntegrationAssociationsList:
    import capo_appintegrations.types.event_integration_association

    out: EventIntegrationAssociationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appintegrations.types.event_integration_association._deserialize_json(
                item
            )
        )
    return out
