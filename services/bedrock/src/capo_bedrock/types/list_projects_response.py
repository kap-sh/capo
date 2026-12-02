"""Generated from Smithy shape ``com.amazonaws.bedrock#ListProjectsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.pagination_token
    import capo_bedrock.types.project_summary_list


class ListProjectsResponse(TypedDict, closed=True):
    project_summaries: "capo_bedrock.types.project_summary_list.ProjectSummaryList"
    """<p>The projects returned for this page, including their details and data retention settings.</p>"""
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>Continuation token; present only when more results exist. Pass it in the next request to fetch the following page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListProjectsResponse) -> dict:
    out: dict = {}
    import capo_bedrock.types.project_summary_list

    out["projectSummaries"] = capo_bedrock.types.project_summary_list.serialize_json(
        value["project_summaries"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListProjectsResponse:
    out: ListProjectsResponse = {}  # type: ignore[typeddict-item]
    if data.get("projectSummaries") is not None:
        import capo_bedrock.types.project_summary_list

        out["project_summaries"] = (
            capo_bedrock.types.project_summary_list.deserialize_json(
                data["projectSummaries"]
            )
        )
    else:
        out["project_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: ListProjectsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "project_summaries" in value:
        import capo_bedrock.types.project_summary_list

        out["project_summaries"] = (
            capo_bedrock.types.project_summary_list.redact_sensitive(
                value["project_summaries"]
            )
        )
    return out
