"""Generated from Smithy shape ``com.amazonaws.rekognition#DescribeProjectsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.extended_pagination_token
    import capo_rekognition.types.project_descriptions


class DescribeProjectsResponse(TypedDict, closed=True):
    project_descriptions: NotRequired[
        "capo_rekognition.types.project_descriptions.ProjectDescriptions"
    ]
    """<p>A list of project descriptions. The list is sorted by the date and time the projects are created.</p>"""
    next_token: NotRequired[
        "capo_rekognition.types.extended_pagination_token.ExtendedPaginationToken"
    ]
    """<p>If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeProjectsResponse:
    out: DescribeProjectsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProjectDescriptions") is not None:
        import capo_rekognition.types.project_descriptions

        out["project_descriptions"] = (
            capo_rekognition.types.project_descriptions._deserialize_aws_json_1_1(
                data["ProjectDescriptions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
