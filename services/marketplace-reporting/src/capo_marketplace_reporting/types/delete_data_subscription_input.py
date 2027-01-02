"""Generated from Smithy shape ``com.amazonaws.marketplacereporting#DeleteDataSubscriptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_reporting.types.data_subscription_identifier


class DeleteDataSubscriptionInput(TypedDict, closed=True):
    data_subscription_identifier: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier"
    """The ARN of the data subscription to delete."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDataSubscriptionInput) -> dict:
    out: dict = {}
    out["dataSubscriptionIdentifier"] = value["data_subscription_identifier"]
    return out
