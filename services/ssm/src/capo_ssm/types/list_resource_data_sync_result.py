"""Generated from Smithy shape ``com.amazonaws.ssm#ListResourceDataSyncResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.next_token
    import capo_ssm.types.resource_data_sync_item_list


class ListResourceDataSyncResult(TypedDict, closed=True):
    resource_data_sync_items: NotRequired[
        "capo_ssm.types.resource_data_sync_item_list.ResourceDataSyncItemList"
    ]
    """<p>A list of your current resource data sync configurations and their statuses.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListResourceDataSyncResult:
    out: ListResourceDataSyncResult = {}  # type: ignore[typeddict-item]
    if data.get("ResourceDataSyncItems") is not None:
        import capo_ssm.types.resource_data_sync_item_list

        out["resource_data_sync_items"] = (
            capo_ssm.types.resource_data_sync_item_list._deserialize_aws_json_1_1(
                data["ResourceDataSyncItems"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
