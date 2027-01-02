"""Generated from Smithy shape ``com.amazonaws.servicecatalog#DescribeTagOptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.tag_option_id


class DescribeTagOptionInput(TypedDict, closed=True):
    id: "capo_service_catalog.types.tag_option_id.TagOptionId"
    """<p>The TagOption identifier.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeTagOptionInput) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeTagOptionInput) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    return out
