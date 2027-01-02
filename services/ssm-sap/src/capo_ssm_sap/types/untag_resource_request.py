"""Generated from Smithy shape ``com.amazonaws.ssmsap#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.ssm_sap_arn
    import capo_ssm_sap.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_ssm_sap.types.ssm_sap_arn.SsmSapArn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tag_keys: "capo_ssm_sap.types.tag_key_list.TagKeyList"
    """<p>Adds/updates or removes credentials for applications registered with AWS Systems Manager for SAP.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
