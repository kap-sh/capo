"""Generated from Smithy shape ``com.amazonaws.eks#InvalidParameterException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_eks.errors import ServiceError

if TYPE_CHECKING:
    import capo_eks.types.string


class InvalidParameterException_(TypedDict, closed=True):
    cluster_name: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon EKS cluster associated with the exception.</p>"""
    nodegroup_name: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon EKS managed node group associated with the exception.</p>"""
    fargate_profile_name: NotRequired["capo_eks.types.string.String"]
    """<p>The Fargate profile associated with the exception.</p>"""
    addon_name: NotRequired["capo_eks.types.string.String"]
    """<p>The specified parameter for the add-on name is invalid. Review the available parameters for the API request</p>"""
    subscription_id: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon EKS subscription ID with the exception.</p>"""
    message: NotRequired["capo_eks.types.string.String"]
    """<p>The specified parameter is invalid. Review the available parameters for the API request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidParameterException_:
    out: InvalidParameterException_ = {}  # type: ignore[typeddict-item]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    if data.get("nodegroupName") is not None:
        out["nodegroup_name"] = data["nodegroupName"]
    if data.get("fargateProfileName") is not None:
        out["fargate_profile_name"] = data["fargateProfileName"]
    if data.get("addonName") is not None:
        out["addon_name"] = data["addonName"]
    if data.get("subscriptionId") is not None:
        out["subscription_id"] = data["subscriptionId"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidParameterException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.eks#InvalidParameterException``."""

    code: str | None = "InvalidParameterException"

    def __init__(
        self,
        data: InvalidParameterException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidParameterException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidParameterException":
        return cls(_deserialize_json(data), message, response=response)
