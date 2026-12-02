"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#PublisherAssociationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_agent_registry_control.types.publisher_association

PublisherAssociationList: TypeAlias = list[
    "capo_agent_registry_control.types.publisher_association.PublisherAssociation"
]


# --- restJson1 ser/de ---
def serialize_json(value: PublisherAssociationList) -> list:
    import capo_agent_registry_control.types.publisher_association

    out: list = []
    for item in value:
        out.append(
            capo_agent_registry_control.types.publisher_association.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> PublisherAssociationList:
    import capo_agent_registry_control.types.publisher_association

    out: PublisherAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_agent_registry_control.types.publisher_association.deserialize_json(
                item
            )
        )
    return out


def redact_sensitive(value: PublisherAssociationList) -> list[Any]:
    import capo_agent_registry_control.types.publisher_association

    return [
        capo_agent_registry_control.types.publisher_association.redact_sensitive(item)
        for item in value
    ]
