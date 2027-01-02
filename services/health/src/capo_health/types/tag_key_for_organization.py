"""Generated from Smithy shape ``com.amazonaws.health#TagKeyForOrganization``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_health.types.boolean
    import capo_health.types.organization_tag_key2


class TagKeyForOrganization(TypedDict, closed=True):
    key: "capo_health.types.organization_tag_key2.OrganizationTagKey2"
    """<p>The tag key name.</p>"""
    enabled_for_event_bridge: "capo_health.types.boolean.Boolean"
    """<p>Whether this tag key is enabled for EventBridge notifications.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeyForOrganization) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    out["enabledForEventBridge"] = value.get("enabled_for_event_bridge", False)
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagKeyForOrganization) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    out["enabledForEventBridge"] = value.get("enabled_for_event_bridge", False)
    return out
