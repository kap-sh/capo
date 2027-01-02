"""Generated from Smithy shape ``com.amazonaws.servicecatalog#UpdateTagOptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.tag_option_active
    import capo_service_catalog.types.tag_option_id
    import capo_service_catalog.types.tag_option_value


class UpdateTagOptionInput(TypedDict, closed=True):
    id: "capo_service_catalog.types.tag_option_id.TagOptionId"
    """<p>The TagOption identifier.</p>"""
    value: NotRequired["capo_service_catalog.types.tag_option_value.TagOptionValue"]
    """<p>The updated value.</p>"""
    active: NotRequired["capo_service_catalog.types.tag_option_active.TagOptionActive"]
    """<p>The updated active state.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateTagOptionInput) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    if "value" in value:
        out["Value"] = value["value"]
    if "active" in value:
        out["Active"] = value["active"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateTagOptionInput) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    if "value" in value:
        out["Value"] = value["value"]
    if "active" in value:
        out["Active"] = value["active"]
    return out
