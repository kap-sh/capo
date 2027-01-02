"""Generated from Smithy shape ``com.amazonaws.marketplacereporting#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_reporting.types.data_subscription_identifier
    import capo_marketplace_reporting.types.tag_map


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier"
    """The ARN of the data subscription to tag."""
    tags: "capo_marketplace_reporting.types.tag_map.TagMap"
    """The tags to add or overwrite. Up to 50 tags; key length 1-128, value length 0-256; keys beginning with the reserved `aws:` prefix are rejected."""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_marketplace_reporting.types.tag_map

    out["tags"] = capo_marketplace_reporting.types.tag_map._serialize_json(
        value["tags"]
    )
    return out
