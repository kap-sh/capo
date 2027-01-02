"""Generated from Smithy shape ``com.amazonaws.eks#CapabilitySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.capability_status
    import capo_eks.types.capability_type
    import capo_eks.types.string
    import capo_eks.types.timestamp


class CapabilitySummary(TypedDict, closed=True):
    capability_name: NotRequired["capo_eks.types.string.String"]
    """<p>The unique name of the capability within the cluster.</p>"""
    arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the capability.</p>"""
    type: NotRequired["capo_eks.types.capability_type.CapabilityType"]
    """<p>The type of capability. Valid values are <code>ACK</code>, <code>ARGOCD</code>, or <code>KRO</code>.</p>"""
    status: NotRequired["capo_eks.types.capability_status.CapabilityStatus"]
    """<p>The current status of the capability.</p>"""
    version: NotRequired["capo_eks.types.string.String"]
    """<p>The version of the capability software that is currently running.</p>"""
    created_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The Unix epoch timestamp in seconds for when the capability was created.</p>"""
    modified_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The Unix epoch timestamp in seconds for when the capability was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CapabilitySummary:
    out: CapabilitySummary = {}  # type: ignore[typeddict-item]
    if data.get("capabilityName") is not None:
        out["capability_name"] = data["capabilityName"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("type") is not None:
        import capo_eks.types.capability_type

        out["type"] = capo_eks.types.capability_type._deserialize_json(data["type"])
    if data.get("status") is not None:
        import capo_eks.types.capability_status

        out["status"] = capo_eks.types.capability_status._deserialize_json(
            data["status"]
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("createdAt") is not None:
        import capo_eks.types.timestamp

        out["created_at"] = capo_eks.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("modifiedAt") is not None:
        import capo_eks.types.timestamp

        out["modified_at"] = capo_eks.types.timestamp._deserialize_json(
            data["modifiedAt"]
        )
    return out
