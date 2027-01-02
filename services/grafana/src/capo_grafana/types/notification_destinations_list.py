"""Generated from Smithy shape ``com.amazonaws.grafana#NotificationDestinationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_grafana.types.notification_destination_type

NotificationDestinationsList: TypeAlias = list[
    "capo_grafana.types.notification_destination_type.NotificationDestinationType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationDestinationsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> NotificationDestinationsList:
    return [item for item in data if item is not None]
