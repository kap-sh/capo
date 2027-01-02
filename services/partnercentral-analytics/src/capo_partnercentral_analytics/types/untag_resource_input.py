"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_analytics.types.catalog
    import capo_partnercentral_analytics.types.data_subscription_identifier
    import capo_partnercentral_analytics.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier"
    """The ARN of the data subscription to untag."""
    catalog: "capo_partnercentral_analytics.types.catalog.Catalog"
    """The catalog the subscription belongs to."""
    tag_keys: "capo_partnercentral_analytics.types.tag_key_list.TagKeyList"
    """The tag keys to remove."""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    out["catalog"] = value["catalog"]
    import capo_partnercentral_analytics.types.tag_key_list

    out["tagKeys"] = capo_partnercentral_analytics.types.tag_key_list._serialize_json(
        value["tag_keys"]
    )
    return out
