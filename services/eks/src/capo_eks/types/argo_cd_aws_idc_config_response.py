"""Generated from Smithy shape ``com.amazonaws.eks#ArgoCdAwsIdcConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class ArgoCdAwsIdcConfigResponse(TypedDict, closed=True):
    idc_instance_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM Identity CenterIAM; Identity Center instance used for authentication.</p>"""
    idc_region: NotRequired["capo_eks.types.string.String"]
    """<p>The Region where the IAM Identity CenterIAM; Identity Center instance is located.</p>"""
    idc_managed_application_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the managed application created in IAM Identity CenterIAM; Identity Center for this Argo CD capability. This application is automatically created and managed by Amazon EKS.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ArgoCdAwsIdcConfigResponse:
    out: ArgoCdAwsIdcConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("idcInstanceArn") is not None:
        out["idc_instance_arn"] = data["idcInstanceArn"]
    if data.get("idcRegion") is not None:
        out["idc_region"] = data["idcRegion"]
    if data.get("idcManagedApplicationArn") is not None:
        out["idc_managed_application_arn"] = data["idcManagedApplicationArn"]
    return out
