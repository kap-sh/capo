"""Generated from Smithy shape ``com.amazonaws.marketplacereporting#DataSubscriptionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_reporting.types.data_subscription_identifier
    import capo_marketplace_reporting.types.seller_dataset_identifier


class DataSubscriptionSummary(TypedDict, closed=True):
    data_subscription_identifier: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier"
    dataset_identifier: "capo_marketplace_reporting.types.seller_dataset_identifier.SellerDatasetIdentifier"


# --- restJson1 ser/de ---
def serialize_json(value: DataSubscriptionSummary) -> dict:
    out: dict = {}
    out["dataSubscriptionIdentifier"] = value["data_subscription_identifier"]
    out["datasetIdentifier"] = value["dataset_identifier"]
    return out


def deserialize_json(data: dict) -> DataSubscriptionSummary:
    out: DataSubscriptionSummary = {}  # type: ignore[typeddict-item]
    if data.get("dataSubscriptionIdentifier") is not None:
        out["data_subscription_identifier"] = data["dataSubscriptionIdentifier"]
    else:
        out["data_subscription_identifier"] = ""
    if data.get("datasetIdentifier") is not None:
        out["dataset_identifier"] = data["datasetIdentifier"]
    else:
        out["dataset_identifier"] = ""
    return out
