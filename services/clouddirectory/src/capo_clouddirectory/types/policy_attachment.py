"""Generated from Smithy shape ``com.amazonaws.clouddirectory#PolicyAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_identifier
    import capo_clouddirectory.types.policy_type


class PolicyAttachment(TypedDict, closed=True):
    policy_id: NotRequired[
        "capo_clouddirectory.types.object_identifier.ObjectIdentifier"
    ]
    """<p>The ID of <code>PolicyAttachment</code>.</p>"""
    object_identifier: NotRequired[
        "capo_clouddirectory.types.object_identifier.ObjectIdentifier"
    ]
    """<p>The <code>ObjectIdentifier</code> that is associated with <code>PolicyAttachment</code>.</p>"""
    policy_type: NotRequired["capo_clouddirectory.types.policy_type.PolicyType"]
    """<p>The type of policy that can be associated with <code>PolicyAttachment</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyAttachment:
    out: PolicyAttachment = {}  # type: ignore[typeddict-item]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    if data.get("ObjectIdentifier") is not None:
        out["object_identifier"] = data["ObjectIdentifier"]
    if data.get("PolicyType") is not None:
        out["policy_type"] = data["PolicyType"]
    return out
