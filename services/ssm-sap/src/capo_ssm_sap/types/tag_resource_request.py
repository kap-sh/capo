"""Generated from Smithy shape ``com.amazonaws.ssmsap#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.ssm_sap_arn
    import capo_ssm_sap.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_ssm_sap.types.ssm_sap_arn.SsmSapArn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: "capo_ssm_sap.types.tag_map.TagMap"
    """<p>The tags on a resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_ssm_sap.types.tag_map

    out["tags"] = capo_ssm_sap.types.tag_map._serialize_json(value["tags"])
    return out
