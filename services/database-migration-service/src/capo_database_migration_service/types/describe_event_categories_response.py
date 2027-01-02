"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeEventCategoriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.event_category_group_list


class DescribeEventCategoriesResponse(TypedDict, closed=True):
    event_category_group_list: NotRequired[
        "capo_database_migration_service.types.event_category_group_list.EventCategoryGroupList"
    ]
    """<p>A list of event categories.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEventCategoriesResponse:
    out: DescribeEventCategoriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventCategoryGroupList") is not None:
        import capo_database_migration_service.types.event_category_group_list

        out["event_category_group_list"] = (
            capo_database_migration_service.types.event_category_group_list._deserialize_aws_json_1_1(
                data["EventCategoryGroupList"]
            )
        )
    return out
