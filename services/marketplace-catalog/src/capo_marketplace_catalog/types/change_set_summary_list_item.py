"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ChangeSetSummaryListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.arn
    import capo_marketplace_catalog.types.change_set_name
    import capo_marketplace_catalog.types.change_status
    import capo_marketplace_catalog.types.date_time_iso8601
    import capo_marketplace_catalog.types.failure_code
    import capo_marketplace_catalog.types.resource_id
    import capo_marketplace_catalog.types.resource_id_list


class ChangeSetSummaryListItem(TypedDict, closed=True):
    change_set_id: NotRequired["capo_marketplace_catalog.types.resource_id.ResourceId"]
    """<p>The unique identifier for a change set.</p>"""
    change_set_arn: NotRequired["capo_marketplace_catalog.types.arn.ARN"]
    """<p>The ARN associated with the unique identifier for the change set referenced in this request.</p>"""
    change_set_name: NotRequired[
        "capo_marketplace_catalog.types.change_set_name.ChangeSetName"
    ]
    """<p>The non-unique name for the change set.</p>"""
    start_time: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>The time, in ISO 8601 format (2018-02-27T13:45:22Z), when the change set was started.</p>"""
    end_time: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>The time, in ISO 8601 format (2018-02-27T13:45:22Z), when the change set was finished.</p>"""
    status: NotRequired["capo_marketplace_catalog.types.change_status.ChangeStatus"]
    """<p>The current status of the change set.</p>"""
    entity_id_list: NotRequired[
        "capo_marketplace_catalog.types.resource_id_list.ResourceIdList"
    ]
    """<p>This object is a list of entity IDs (string) that are a part of a change set. The entity ID list is a maximum of 20 entities. It must contain at least one entity.</p>"""
    failure_code: NotRequired["capo_marketplace_catalog.types.failure_code.FailureCode"]
    """<p>Returned if the change set is in <code>FAILED</code> status. Can be either <code>CLIENT_ERROR</code>, which means that there are issues with the request (see the <code>ErrorDetailList</code> of <code>DescribeChangeSet</code>), or <code>SERVER_FAULT</code>, which means that there is a problem in the system, and you should retry your request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChangeSetSummaryListItem:
    out: ChangeSetSummaryListItem = {}  # type: ignore[typeddict-item]
    if data.get("ChangeSetId") is not None:
        out["change_set_id"] = data["ChangeSetId"]
    if data.get("ChangeSetArn") is not None:
        out["change_set_arn"] = data["ChangeSetArn"]
    if data.get("ChangeSetName") is not None:
        out["change_set_name"] = data["ChangeSetName"]
    if data.get("StartTime") is not None:
        out["start_time"] = data["StartTime"]
    if data.get("EndTime") is not None:
        out["end_time"] = data["EndTime"]
    if data.get("Status") is not None:
        import capo_marketplace_catalog.types.change_status

        out["status"] = capo_marketplace_catalog.types.change_status._deserialize_json(
            data["Status"]
        )
    if data.get("EntityIdList") is not None:
        import capo_marketplace_catalog.types.resource_id_list

        out["entity_id_list"] = (
            capo_marketplace_catalog.types.resource_id_list._deserialize_json(
                data["EntityIdList"]
            )
        )
    if data.get("FailureCode") is not None:
        import capo_marketplace_catalog.types.failure_code

        out["failure_code"] = (
            capo_marketplace_catalog.types.failure_code._deserialize_json(
                data["FailureCode"]
            )
        )
    return out
