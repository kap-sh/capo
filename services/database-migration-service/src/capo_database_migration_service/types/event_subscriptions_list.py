"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#EventSubscriptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.event_subscription

EventSubscriptionsList: TypeAlias = list[
    "capo_database_migration_service.types.event_subscription.EventSubscription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EventSubscriptionsList:
    import capo_database_migration_service.types.event_subscription

    out: EventSubscriptionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.event_subscription._deserialize_aws_json_1_1(
                item
            )
        )
    return out
