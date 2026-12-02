"""Generated from Smithy shape ``com.amazonaws.eks#WorkloadIdentityConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boxed_boolean
    import capo_eks.types.string


class WorkloadIdentityConfigResponse(TypedDict, closed=True):
    enabled: NotRequired["capo_eks.types.boxed_boolean.BoxedBoolean"]
    """<p>Whether workload identity is enabled for the association. When this value is <code>false</code>, the <code>templateArn</code> and <code>providerArn</code> values, if present, aren't in effect.</p>"""
    template_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM workload identity template that's stored on the association.</p>"""
    provider_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM Workload Identity Provider that's stored on the association.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: WorkloadIdentityConfigResponse) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    if "template_arn" in value:
        out["templateArn"] = value["template_arn"]
    if "provider_arn" in value:
        out["providerArn"] = value["provider_arn"]
    return out


def deserialize_json(data: dict) -> WorkloadIdentityConfigResponse:
    out: WorkloadIdentityConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    if data.get("templateArn") is not None:
        out["template_arn"] = data["templateArn"]
    if data.get("providerArn") is not None:
        out["provider_arn"] = data["providerArn"]
    return out
