"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#SnsMessageAttributeValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.string


class SnsMessageAttributeValue(TypedDict, closed=True):
    data_type: "capo_eventbridgev2.types.string.String"
    """<p>Attribute data type. Requiredness and the accepted vocabulary belong to SNS, which rejects an attribute without a data type on delivery.</p>"""
    string_value: NotRequired["capo_eventbridgev2.types.string.String"]
    """<p>String attribute value. A JSONata expression resolves once per delivered event.</p>"""
    binary_value: NotRequired["capo_eventbridgev2.types.string.String"]
    """<p>Base64-encoded literal binary attribute value.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SnsMessageAttributeValue) -> dict:
    out: dict = {}
    out["DataType"] = value.get("data_type", "")
    if "string_value" in value:
        out["StringValue"] = value["string_value"]
    if "binary_value" in value:
        out["BinaryValue"] = value["binary_value"]
    return out


def _deserialize_cbor(data: dict) -> SnsMessageAttributeValue:
    out: SnsMessageAttributeValue = {}  # type: ignore[typeddict-item]
    if data.get("DataType") is not None:
        out["data_type"] = data["DataType"]
    else:
        out["data_type"] = ""
    if data.get("StringValue") is not None:
        out["string_value"] = data["StringValue"]
    if data.get("BinaryValue") is not None:
        out["binary_value"] = data["BinaryValue"]
    return out
