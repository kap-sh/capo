"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeKnowledgeBaseRefreshScheduleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.knowledge_base_arn
    import capo_quicksight.types.knowledge_base_refresh_schedule_summary
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeKnowledgeBaseRefreshScheduleResponse(TypedDict, closed=True):
    schedule: "capo_quicksight.types.knowledge_base_refresh_schedule_summary.KnowledgeBaseRefreshScheduleSummary"
    """<p>The refresh schedule for the knowledge base.</p>"""
    knowledge_base_arn: "capo_quicksight.types.knowledge_base_arn.KnowledgeBaseArn"
    """<p>The Amazon Resource Name (ARN) of the knowledge base that the schedule applies to.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: NotRequired["capo_quicksight.types.status_code.StatusCode"]
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeKnowledgeBaseRefreshScheduleResponse) -> dict:
    out: dict = {}
    import capo_quicksight.types.knowledge_base_refresh_schedule_summary

    out["Schedule"] = (
        capo_quicksight.types.knowledge_base_refresh_schedule_summary.serialize_json(
            value["schedule"]
        )
    )
    out["KnowledgeBaseArn"] = value["knowledge_base_arn"]
    if "request_id" in value:
        out["RequestId"] = value["request_id"]
    return out


def deserialize_json(data: dict) -> DescribeKnowledgeBaseRefreshScheduleResponse:
    out: DescribeKnowledgeBaseRefreshScheduleResponse = {}  # type: ignore[typeddict-item]
    if data.get("Schedule") is not None:
        import capo_quicksight.types.knowledge_base_refresh_schedule_summary

        out["schedule"] = (
            capo_quicksight.types.knowledge_base_refresh_schedule_summary.deserialize_json(
                data["Schedule"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeKnowledgeBaseRefreshScheduleResponse.schedule required"
        )
    if data.get("KnowledgeBaseArn") is not None:
        out["knowledge_base_arn"] = data["KnowledgeBaseArn"]
    else:
        out["knowledge_base_arn"] = ""
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
