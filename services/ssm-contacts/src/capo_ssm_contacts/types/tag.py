"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#Tag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.tag_key
    import capo_ssm_contacts.types.tag_value


class Tag(TypedDict, closed=True):
    key: NotRequired["capo_ssm_contacts.types.tag_key.TagKey"]
    """<p>Name of the object key.</p>"""
    value: NotRequired["capo_ssm_contacts.types.tag_value.TagValue"]
    """<p>Value of the tag.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Tag) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> Tag:
    out: Tag = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
