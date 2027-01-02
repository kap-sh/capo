"""Generated from Smithy shape ``com.amazonaws.eks#ConnectorConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string
    import capo_eks.types.timestamp


class ConnectorConfigResponse(TypedDict, closed=True):
    activation_id: NotRequired["capo_eks.types.string.String"]
    """<p>A unique ID associated with the cluster for registration purposes.</p>"""
    activation_code: NotRequired["capo_eks.types.string.String"]
    """<p>A unique code associated with the cluster for registration purposes.</p>"""
    activation_expiry: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The expiration time of the connected cluster. The cluster's YAML file must be applied through the native provider.</p>"""
    provider: NotRequired["capo_eks.types.string.String"]
    """<p>The cluster's cloud service provider.</p>"""
    role_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the role to communicate with services from the connected Kubernetes cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectorConfigResponse:
    out: ConnectorConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("activationId") is not None:
        out["activation_id"] = data["activationId"]
    if data.get("activationCode") is not None:
        out["activation_code"] = data["activationCode"]
    if data.get("activationExpiry") is not None:
        import capo_eks.types.timestamp

        out["activation_expiry"] = capo_eks.types.timestamp._deserialize_json(
            data["activationExpiry"]
        )
    if data.get("provider") is not None:
        out["provider"] = data["provider"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    return out
