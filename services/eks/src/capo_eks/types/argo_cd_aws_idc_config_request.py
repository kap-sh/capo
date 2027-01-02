"""Generated from Smithy shape ``com.amazonaws.eks#ArgoCdAwsIdcConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class ArgoCdAwsIdcConfigRequest(TypedDict, closed=True):
    idc_instance_arn: "capo_eks.types.string.String"
    """<p>The Amazon Resource Name (ARN) of the IAM Identity CenterIAM; Identity Center instance to use for authentication.</p>"""
    idc_region: NotRequired["capo_eks.types.string.String"]
    """<p>The Region where your IAM Identity CenterIAM; Identity Center instance is located.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ArgoCdAwsIdcConfigRequest) -> dict:
    out: dict = {}
    out["idcInstanceArn"] = value["idc_instance_arn"]
    if "idc_region" in value:
        out["idcRegion"] = value["idc_region"]
    return out
