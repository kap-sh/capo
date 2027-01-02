"""Generated from Smithy shape ``com.amazonaws.servicecatalog#CreateTagOptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.tag_option_key
    import capo_service_catalog.types.tag_option_value


class CreateTagOptionInput(TypedDict, closed=True):
    key: "capo_service_catalog.types.tag_option_key.TagOptionKey"
    """<p>The TagOption key.</p>"""
    value: "capo_service_catalog.types.tag_option_value.TagOptionValue"
    """<p>The TagOption value.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateTagOptionInput) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    out["Value"] = value["value"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateTagOptionInput) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    out["Value"] = value["value"]
    return out
