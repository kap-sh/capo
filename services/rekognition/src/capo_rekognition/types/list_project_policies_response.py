"""Generated from Smithy shape ``com.amazonaws.rekognition#ListProjectPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.extended_pagination_token
    import capo_rekognition.types.project_policies


class ListProjectPoliciesResponse(TypedDict, closed=True):
    project_policies: NotRequired[
        "capo_rekognition.types.project_policies.ProjectPolicies"
    ]
    """<p>A list of project policies attached to the project.</p>"""
    next_token: NotRequired[
        "capo_rekognition.types.extended_pagination_token.ExtendedPaginationToken"
    ]
    """<p>If the response is truncated, Amazon Rekognition returns this token that you can use in the subsequent request to retrieve the next set of project policies.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListProjectPoliciesResponse:
    out: ListProjectPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProjectPolicies") is not None:
        import capo_rekognition.types.project_policies

        out["project_policies"] = (
            capo_rekognition.types.project_policies._deserialize_aws_json_1_1(
                data["ProjectPolicies"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
