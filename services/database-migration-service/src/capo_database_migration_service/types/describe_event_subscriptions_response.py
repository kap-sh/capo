"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeEventSubscriptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.event_subscriptions_list
    import capo_database_migration_service.types.string


class DescribeEventSubscriptionsResponse(TypedDict, closed=True):
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p> An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>. </p>"""
    event_subscriptions_list: NotRequired[
        "capo_database_migration_service.types.event_subscriptions_list.EventSubscriptionsList"
    ]
    """<p>A list of event subscriptions.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEventSubscriptionsResponse:
    out: DescribeEventSubscriptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("EventSubscriptionsList") is not None:
        import capo_database_migration_service.types.event_subscriptions_list

        out["event_subscriptions_list"] = (
            capo_database_migration_service.types.event_subscriptions_list._deserialize_aws_json_1_1(
                data["EventSubscriptionsList"]
            )
        )
    return out
