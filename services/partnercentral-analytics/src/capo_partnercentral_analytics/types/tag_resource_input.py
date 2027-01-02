"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_analytics.types.catalog
    import capo_partnercentral_analytics.types.data_subscription_identifier
    import capo_partnercentral_analytics.types.tag_map


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier"
    """The ARN of the data subscription to tag."""
    catalog: "capo_partnercentral_analytics.types.catalog.Catalog"
    """The catalog the subscription belongs to."""
    tags: "capo_partnercentral_analytics.types.tag_map.TagMap"
    """The tags to add or overwrite. Up to 50 tags; key length 1-128, value length 0-256; keys beginning with the reserved `aws:` prefix are rejected."""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    out["catalog"] = value["catalog"]
    import capo_partnercentral_analytics.types.tag_map

    out["tags"] = capo_partnercentral_analytics.types.tag_map._serialize_json(
        value["tags"]
    )
    return out
