"""Generated from Smithy shape ``com.amazonaws.appmonetization#OneTimePriceDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.display_name
    import capo_appmonetization.types.metric_id
    import capo_appmonetization.types.price
    import capo_appmonetization.types.quota_amount


class OneTimePriceDefinition(TypedDict, closed=True):
    name: "capo_appmonetization.types.display_name.DisplayName"
    """A human-readable display name for the one-time price."""
    price: "capo_appmonetization.types.price.Price"
    """The amount and currency charged for one purchase of the one-time price."""
    metric_id: "capo_appmonetization.types.metric_id.MetricId"
    """The metric one purchase credits."""
    capacity: "capo_appmonetization.types.quota_amount.QuotaAmount"
    """The units of metricId one purchase credits."""


# --- restJson1 ser/de ---
def _serialize_json(value: OneTimePriceDefinition) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_appmonetization.types.price

    out["price"] = capo_appmonetization.types.price._serialize_json(value["price"])
    out["metricId"] = value["metric_id"]
    out["capacity"] = value["capacity"]
    return out


def _deserialize_json(data: dict) -> OneTimePriceDefinition:
    out: OneTimePriceDefinition = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("price") is not None:
        import capo_appmonetization.types.price

        out["price"] = capo_appmonetization.types.price._deserialize_json(data["price"])
    else:
        raise DeserializationError("OneTimePriceDefinition.price required")
    if data.get("metricId") is not None:
        out["metric_id"] = data["metricId"]
    else:
        out["metric_id"] = ""
    if data.get("capacity") is not None:
        out["capacity"] = data["capacity"]
    else:
        out["capacity"] = 0
    return out
