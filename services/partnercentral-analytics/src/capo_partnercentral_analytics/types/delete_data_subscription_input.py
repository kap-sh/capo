"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#DeleteDataSubscriptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_analytics.types.catalog
    import capo_partnercentral_analytics.types.data_subscription_identifier


class DeleteDataSubscriptionInput(TypedDict, closed=True):
    catalog: "capo_partnercentral_analytics.types.catalog.Catalog"
    """The catalog the subscription belongs to."""
    data_subscription_identifier: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier"
    """The ARN of the data subscription to delete."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteDataSubscriptionInput) -> dict:
    out: dict = {}
    out["catalog"] = value["catalog"]
    out["dataSubscriptionIdentifier"] = value["data_subscription_identifier"]
    return out


def deserialize_json(data: dict) -> DeleteDataSubscriptionInput:
    out: DeleteDataSubscriptionInput = {}  # type: ignore[typeddict-item]
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    else:
        out["catalog"] = ""
    if data.get("dataSubscriptionIdentifier") is not None:
        out["data_subscription_identifier"] = data["dataSubscriptionIdentifier"]
    else:
        out["data_subscription_identifier"] = ""
    return out
