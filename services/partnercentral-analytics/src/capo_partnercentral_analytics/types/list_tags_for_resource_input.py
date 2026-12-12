"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_analytics.types.catalog
    import capo_partnercentral_analytics.types.data_subscription_identifier


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier"
    """The ARN of the data subscription."""
    catalog: "capo_partnercentral_analytics.types.catalog.Catalog"
    """The catalog the subscription belongs to."""


# --- restJson1 ser/de ---
def serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    out["catalog"] = value["catalog"]
    return out


def deserialize_json(data: dict) -> ListTagsForResourceInput:
    out: ListTagsForResourceInput = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    else:
        out["catalog"] = ""
    return out
