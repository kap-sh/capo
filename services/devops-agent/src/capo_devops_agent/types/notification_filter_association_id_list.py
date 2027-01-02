"""Generated from Smithy shape ``com.amazonaws.devopsagent#NotificationFilterAssociationIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.association_id

NotificationFilterAssociationIdList: TypeAlias = list[
    "capo_devops_agent.types.association_id.AssociationId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationFilterAssociationIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> NotificationFilterAssociationIdList:
    return [item for item in data if item is not None]
