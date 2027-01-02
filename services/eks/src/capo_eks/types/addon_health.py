"""Generated from Smithy shape ``com.amazonaws.eks#AddonHealth``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.addon_issue_list


class AddonHealth(TypedDict, closed=True):
    issues: NotRequired["capo_eks.types.addon_issue_list.AddonIssueList"]
    """<p>An object representing the health issues for an add-on.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddonHealth:
    out: AddonHealth = {}  # type: ignore[typeddict-item]
    if data.get("issues") is not None:
        import capo_eks.types.addon_issue_list

        out["issues"] = capo_eks.types.addon_issue_list._deserialize_json(
            data["issues"]
        )
    return out
