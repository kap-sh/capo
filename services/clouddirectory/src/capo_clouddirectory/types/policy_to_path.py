"""Generated from Smithy shape ``com.amazonaws.clouddirectory#PolicyToPath``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.path_string
    import capo_clouddirectory.types.policy_attachment_list


class PolicyToPath(TypedDict, closed=True):
    path: NotRequired["capo_clouddirectory.types.path_string.PathString"]
    """<p>The path that is referenced from the root.</p>"""
    policies: NotRequired[
        "capo_clouddirectory.types.policy_attachment_list.PolicyAttachmentList"
    ]
    """<p>List of policy objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyToPath:
    out: PolicyToPath = {}  # type: ignore[typeddict-item]
    if data.get("Path") is not None:
        out["path"] = data["Path"]
    if data.get("Policies") is not None:
        import capo_clouddirectory.types.policy_attachment_list

        out["policies"] = (
            capo_clouddirectory.types.policy_attachment_list._deserialize_json(
                data["Policies"]
            )
        )
    return out
