"""Generated from Smithy shape ``com.amazonaws.eks#ClusterIssue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.cluster_issue_code
    import capo_eks.types.string
    import capo_eks.types.string_list


class ClusterIssue(TypedDict, closed=True):
    code: NotRequired["capo_eks.types.cluster_issue_code.ClusterIssueCode"]
    """<p>The error code of the issue.</p>"""
    message: NotRequired["capo_eks.types.string.String"]
    """<p>A description of the issue.</p>"""
    resource_ids: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>The resource IDs that the issue relates to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClusterIssue:
    out: ClusterIssue = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_eks.types.cluster_issue_code

        out["code"] = capo_eks.types.cluster_issue_code._deserialize_json(data["code"])
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("resourceIds") is not None:
        import capo_eks.types.string_list

        out["resource_ids"] = capo_eks.types.string_list._deserialize_json(
            data["resourceIds"]
        )
    return out
