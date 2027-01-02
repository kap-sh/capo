"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CreateEventSubscriptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.event_subscription


class CreateEventSubscriptionResponse(TypedDict, closed=True):
    event_subscription: NotRequired[
        "capo_database_migration_service.types.event_subscription.EventSubscription"
    ]
    """<p>The event subscription that was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateEventSubscriptionResponse:
    out: CreateEventSubscriptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventSubscription") is not None:
        import capo_database_migration_service.types.event_subscription

        out["event_subscription"] = (
            capo_database_migration_service.types.event_subscription._deserialize_aws_json_1_1(
                data["EventSubscription"]
            )
        )
    return out
