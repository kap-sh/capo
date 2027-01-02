"""Generated from Smithy shape ``com.amazonaws.servicecatalog#DisassociateTagOptionFromResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.resource_id
    import capo_service_catalog.types.tag_option_id


class DisassociateTagOptionFromResourceInput(TypedDict, closed=True):
    resource_id: "capo_service_catalog.types.resource_id.ResourceId"
    """<p>The resource identifier.</p>"""
    tag_option_id: "capo_service_catalog.types.tag_option_id.TagOptionId"
    """<p>The TagOption identifier.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateTagOptionFromResourceInput) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    out["TagOptionId"] = value["tag_option_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateTagOptionFromResourceInput) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    out["TagOptionId"] = value["tag_option_id"]
    return out
