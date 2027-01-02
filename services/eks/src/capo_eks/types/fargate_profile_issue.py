"""Generated from Smithy shape ``com.amazonaws.eks#FargateProfileIssue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.fargate_profile_issue_code
    import capo_eks.types.string
    import capo_eks.types.string_list


class FargateProfileIssue(TypedDict, closed=True):
    code: NotRequired[
        "capo_eks.types.fargate_profile_issue_code.FargateProfileIssueCode"
    ]
    """<p>A brief description of the error.</p>"""
    message: NotRequired["capo_eks.types.string.String"]
    """<p>The error message associated with the issue.</p>"""
    resource_ids: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>The Amazon Web Services resources that are affected by this issue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FargateProfileIssue:
    out: FargateProfileIssue = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_eks.types.fargate_profile_issue_code

        out["code"] = capo_eks.types.fargate_profile_issue_code._deserialize_json(
            data["code"]
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("resourceIds") is not None:
        import capo_eks.types.string_list

        out["resource_ids"] = capo_eks.types.string_list._deserialize_json(
            data["resourceIds"]
        )
    return out
