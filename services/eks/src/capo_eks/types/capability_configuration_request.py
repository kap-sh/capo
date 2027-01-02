"""Generated from Smithy shape ``com.amazonaws.eks#CapabilityConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.ack_config_request
    import capo_eks.types.argo_cd_config_request


class CapabilityConfigurationRequest(TypedDict, closed=True):
    argo_cd: NotRequired["capo_eks.types.argo_cd_config_request.ArgoCdConfigRequest"]
    """<p>Configuration settings specific to Argo CD capabilities. This field is only used when creating or updating an Argo CD capability.</p>"""
    ack: NotRequired["capo_eks.types.ack_config_request.AckConfigRequest"]
    """<p>Configuration settings specific to ACK (Amazon Web Services Controllers for Kubernetes) capabilities. This field is only used when creating or updating an ACK capability.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CapabilityConfigurationRequest) -> dict:
    out: dict = {}
    if "argo_cd" in value:
        import capo_eks.types.argo_cd_config_request

        out["argoCd"] = capo_eks.types.argo_cd_config_request._serialize_json(
            value["argo_cd"]
        )
    if "ack" in value:
        import capo_eks.types.ack_config_request

        out["ack"] = capo_eks.types.ack_config_request._serialize_json(value["ack"])
    return out
