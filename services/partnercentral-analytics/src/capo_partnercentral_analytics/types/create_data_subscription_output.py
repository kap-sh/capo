"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#CreateDataSubscriptionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_analytics.types.data_subscription_identifier


class CreateDataSubscriptionOutput(TypedDict, closed=True):
    data_subscription_identifier: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier"
    """The ARN of the created data subscription."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateDataSubscriptionOutput) -> dict:
    out: dict = {}
    out["dataSubscriptionIdentifier"] = value["data_subscription_identifier"]
    return out


def deserialize_json(data: dict) -> CreateDataSubscriptionOutput:
    out: CreateDataSubscriptionOutput = {}  # type: ignore[typeddict-item]
    if data.get("dataSubscriptionIdentifier") is not None:
        out["data_subscription_identifier"] = data["dataSubscriptionIdentifier"]
    else:
        out["data_subscription_identifier"] = ""
    return out
