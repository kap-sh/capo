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
def serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_ssm_sap.types.tag_map

    out["tags"] = capo_ssm_sap.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> TagResourceRequest:
    out: TagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("tags") is not None:
        import capo_ssm_sap.types.tag_map

        out["tags"] = capo_ssm_sap.types.tag_map.deserialize_json(data["tags"])
    else:
        out["tags"] = {}
    return out
