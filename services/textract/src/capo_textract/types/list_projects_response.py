"""Generated from Smithy shape ``com.amazonaws.textract#ListProjectsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.intelligence_pagination_token
    import capo_textract.types.project_summary_list


class ListProjectsResponse(TypedDict, closed=True):
    projects: "capo_textract.types.project_summary_list.ProjectSummaryList"
    """<p>A list of project summaries that match the request.</p>"""
    next_token: NotRequired[
        "capo_textract.types.intelligence_pagination_token.IntelligencePaginationToken"
    ]
    """<p>A pagination token to use in a subsequent call to <code>ListProjects</code> to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListProjectsResponse) -> dict:
    out: dict = {}
    import capo_textract.types.project_summary_list

    out["Projects"] = capo_textract.types.project_summary_list.serialize_aws_json_1_1(
        value["projects"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListProjectsResponse:
    out: ListProjectsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Projects") is not None:
        import capo_textract.types.project_summary_list

        out["projects"] = (
            capo_textract.types.project_summary_list.deserialize_aws_json_1_1(
                data["Projects"]
            )
        )
    else:
        out["projects"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListProjectsResponse) -> dict:
    out: dict = {}
    import capo_textract.types.project_summary_list

    out["Projects"] = capo_textract.types.project_summary_list.serialize_cbor(
        value["projects"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListProjectsResponse:
    out: ListProjectsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Projects") is not None:
        import capo_textract.types.project_summary_list

        out["projects"] = capo_textract.types.project_summary_list.deserialize_cbor(
            data["Projects"]
        )
    else:
        out["projects"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
