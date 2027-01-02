"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#GetDataSubscriptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_analytics.types.catalog
    import capo_partnercentral_analytics.types.data_subscription_identifier


class GetDataSubscriptionInput(TypedDict, closed=True):
    catalog: "capo_partnercentral_analytics.types.catalog.Catalog"
    """The catalog the subscription belongs to."""
    data_subscription_identifier: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier"
    """The ARN of the data subscription."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDataSubscriptionInput) -> dict:
    out: dict = {}
    out["catalog"] = value["catalog"]
    out["dataSubscriptionIdentifier"] = value["data_subscription_identifier"]
    return out
