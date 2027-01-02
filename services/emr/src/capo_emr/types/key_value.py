"""Generated from Smithy shape ``com.amazonaws.emr#KeyValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.xml_string


class KeyValue(TypedDict, closed=True):
    key: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The unique identifier of a key-value pair.</p>"""
    value: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The value part of the identified key.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KeyValue) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> KeyValue:
    out: KeyValue = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
