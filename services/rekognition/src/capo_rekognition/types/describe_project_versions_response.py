"""Generated from Smithy shape ``com.amazonaws.rekognition#DescribeProjectVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.extended_pagination_token
    import capo_rekognition.types.project_version_descriptions


class DescribeProjectVersionsResponse(TypedDict, closed=True):
    project_version_descriptions: NotRequired[
        "capo_rekognition.types.project_version_descriptions.ProjectVersionDescriptions"
    ]
    """<p>A list of project version descriptions. The list is sorted by the creation date and time of the project versions, latest to earliest.</p>"""
    next_token: NotRequired[
        "capo_rekognition.types.extended_pagination_token.ExtendedPaginationToken"
    ]
    """<p>If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeProjectVersionsResponse:
    out: DescribeProjectVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProjectVersionDescriptions") is not None:
        import capo_rekognition.types.project_version_descriptions

        out["project_version_descriptions"] = (
            capo_rekognition.types.project_version_descriptions._deserialize_aws_json_1_1(
                data["ProjectVersionDescriptions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
