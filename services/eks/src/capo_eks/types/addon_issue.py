"""Generated from Smithy shape ``com.amazonaws.eks#AddonIssue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.addon_issue_code
    import capo_eks.types.string
    import capo_eks.types.string_list


class AddonIssue(TypedDict, closed=True):
    code: NotRequired["capo_eks.types.addon_issue_code.AddonIssueCode"]
    """<p>A code that describes the type of issue.</p>"""
    message: NotRequired["capo_eks.types.string.String"]
    """<p>A message that provides details about the issue and what might cause it.</p>"""
    resource_ids: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>The resource IDs of the issue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddonIssue:
    out: AddonIssue = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_eks.types.addon_issue_code

        out["code"] = capo_eks.types.addon_issue_code._deserialize_json(data["code"])
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("resourceIds") is not None:
        import capo_eks.types.string_list

        out["resource_ids"] = capo_eks.types.string_list._deserialize_json(
            data["resourceIds"]
        )
    return out
