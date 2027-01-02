"""Generated from Smithy shape ``com.amazonaws.kiroadmin#Tag``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.tag_key
    import capo_kiro_admin.types.tag_value


class Tag(TypedDict, closed=True):
    key: "capo_kiro_admin.types.tag_key.TagKey"
    """The key of the tag."""
    value: "capo_kiro_admin.types.tag_value.TagValue"
    """The value of the tag."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Tag) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    out["value"] = value["value"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Tag) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    out["value"] = value["value"]
    return out
