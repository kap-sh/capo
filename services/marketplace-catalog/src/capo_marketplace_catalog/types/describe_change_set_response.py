"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#DescribeChangeSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.arn
    import capo_marketplace_catalog.types.change_set_description
    import capo_marketplace_catalog.types.change_set_name
    import capo_marketplace_catalog.types.change_status
    import capo_marketplace_catalog.types.date_time_iso8601
    import capo_marketplace_catalog.types.exception_message_content
    import capo_marketplace_catalog.types.failure_code
    import capo_marketplace_catalog.types.intent
    import capo_marketplace_catalog.types.resource_id


class DescribeChangeSetResponse(TypedDict, closed=True):
    change_set_id: NotRequired["capo_marketplace_catalog.types.resource_id.ResourceId"]
    """<p>Required. The unique identifier for the change set referenced in this request.</p>"""
    change_set_arn: NotRequired["capo_marketplace_catalog.types.arn.ARN"]
    """<p>The ARN associated with the unique identifier for the change set referenced in this request.</p>"""
    change_set_name: NotRequired[
        "capo_marketplace_catalog.types.change_set_name.ChangeSetName"
    ]
    """<p>The optional name provided in the <code>StartChangeSet</code> request. If you do not provide a name, one is set by default.</p>"""
    intent: NotRequired["capo_marketplace_catalog.types.intent.Intent"]
    """<p>The optional intent provided in the <code>StartChangeSet</code> request. If you do not provide an intent, <code>APPLY</code> is set by default.</p>"""
    start_time: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>The date and time, in ISO 8601 format (2018-02-27T13:45:22Z), the request started. </p>"""
    end_time: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>The date and time, in ISO 8601 format (2018-02-27T13:45:22Z), the request transitioned to a terminal state. The change cannot transition to a different state. Null if the request is not in a terminal state. </p>"""
    status: NotRequired["capo_marketplace_catalog.types.change_status.ChangeStatus"]
    """<p>The status of the change request.</p>"""
    failure_code: NotRequired["capo_marketplace_catalog.types.failure_code.FailureCode"]
    """<p>Returned if the change set is in <code>FAILED</code> status. Can be either <code>CLIENT_ERROR</code>, which means that there are issues with the request (see the <code>ErrorDetailList</code>), or <code>SERVER_FAULT</code>, which means that there is a problem in the system, and you should retry your request.</p>"""
    failure_description: NotRequired[
        "capo_marketplace_catalog.types.exception_message_content.ExceptionMessageContent"
    ]
    """<p>Returned if there is a failure on the change set, but that failure is not related to any of the changes in the request.</p>"""
    change_set: NotRequired[
        "capo_marketplace_catalog.types.change_set_description.ChangeSetDescription"
    ]
    """<p>An array of <code>ChangeSummary</code> objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeChangeSetResponse:
    out: DescribeChangeSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChangeSetId") is not None:
        out["change_set_id"] = data["ChangeSetId"]
    if data.get("ChangeSetArn") is not None:
        out["change_set_arn"] = data["ChangeSetArn"]
    if data.get("ChangeSetName") is not None:
        out["change_set_name"] = data["ChangeSetName"]
    if data.get("Intent") is not None:
        import capo_marketplace_catalog.types.intent

        out["intent"] = capo_marketplace_catalog.types.intent._deserialize_json(
            data["Intent"]
        )
    if data.get("StartTime") is not None:
        out["start_time"] = data["StartTime"]
    if data.get("EndTime") is not None:
        out["end_time"] = data["EndTime"]
    if data.get("Status") is not None:
        import capo_marketplace_catalog.types.change_status

        out["status"] = capo_marketplace_catalog.types.change_status._deserialize_json(
            data["Status"]
        )
    if data.get("FailureCode") is not None:
        import capo_marketplace_catalog.types.failure_code

        out["failure_code"] = (
            capo_marketplace_catalog.types.failure_code._deserialize_json(
                data["FailureCode"]
            )
        )
    if data.get("FailureDescription") is not None:
        out["failure_description"] = data["FailureDescription"]
    if data.get("ChangeSet") is not None:
        import capo_marketplace_catalog.types.change_set_description

        out["change_set"] = (
            capo_marketplace_catalog.types.change_set_description._deserialize_json(
                data["ChangeSet"]
            )
        )
    return out
