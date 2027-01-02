"""Generated from Smithy shape ``com.amazonaws.health#OrganizationTag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.organization_tag_type
    import capo_health.types.tag_key
    import capo_health.types.tag_value


class OrganizationTag(TypedDict, closed=True):
    key: NotRequired["capo_health.types.tag_key.tagKey"]
    """<p>The tag key.</p>"""
    value: NotRequired["capo_health.types.tag_value.tagValue"]
    """<p>The tag value.</p>"""
    type: NotRequired["capo_health.types.organization_tag_type.OrganizationTagType"]
    """<p>The type of organization tag.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OrganizationTag:
    out: OrganizationTag = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("type") is not None:
        import capo_health.types.organization_tag_type

        out["type"] = capo_health.types.organization_tag_type._deserialize_aws_json_1_1(
            data["type"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> OrganizationTag:
    out: OrganizationTag = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("type") is not None:
        import capo_health.types.organization_tag_type

        out["type"] = capo_health.types.organization_tag_type._deserialize_cbor(
            data["type"]
        )
    return out
