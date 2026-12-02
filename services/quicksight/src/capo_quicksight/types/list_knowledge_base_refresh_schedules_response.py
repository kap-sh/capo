"""Generated from Smithy shape ``com.amazonaws.quicksight#ListKnowledgeBaseRefreshSchedulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.knowledge_base_arn
    import capo_quicksight.types.knowledge_base_refresh_schedule_list
    import capo_quicksight.types.next_token
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListKnowledgeBaseRefreshSchedulesResponse(TypedDict, closed=True):
    schedule_summaries: "capo_quicksight.types.knowledge_base_refresh_schedule_list.KnowledgeBaseRefreshScheduleList"
    """<p>A list of refresh schedules for the knowledge base.</p>"""
    knowledge_base_arn: "capo_quicksight.types.knowledge_base_arn.KnowledgeBaseArn"
    """<p>The Amazon Resource Name (ARN) of the knowledge base that the schedules apply to.</p>"""
    next_token: NotRequired["capo_quicksight.types.next_token.NextToken"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: NotRequired["capo_quicksight.types.status_code.StatusCode"]
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListKnowledgeBaseRefreshSchedulesResponse) -> dict:
    out: dict = {}
    import capo_quicksight.types.knowledge_base_refresh_schedule_list

    out["ScheduleSummaries"] = (
        capo_quicksight.types.knowledge_base_refresh_schedule_list.serialize_json(
            value["schedule_summaries"]
        )
    )
    out["KnowledgeBaseArn"] = value["knowledge_base_arn"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "request_id" in value:
        out["RequestId"] = value["request_id"]
    return out


def deserialize_json(data: dict) -> ListKnowledgeBaseRefreshSchedulesResponse:
    out: ListKnowledgeBaseRefreshSchedulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ScheduleSummaries") is not None:
        import capo_quicksight.types.knowledge_base_refresh_schedule_list

        out["schedule_summaries"] = (
            capo_quicksight.types.knowledge_base_refresh_schedule_list.deserialize_json(
                data["ScheduleSummaries"]
            )
        )
    else:
        out["schedule_summaries"] = []
    if data.get("KnowledgeBaseArn") is not None:
        out["knowledge_base_arn"] = data["KnowledgeBaseArn"]
    else:
        out["knowledge_base_arn"] = ""
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
