"""Generated from Smithy shape ``com.amazonaws.marketplacereporting#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_reporting.types.data_subscription_identifier


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier"
    """The ARN of the data subscription."""


# --- restJson1 ser/de ---
def serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    return out


def deserialize_json(data: dict) -> ListTagsForResourceInput:
    out: ListTagsForResourceInput = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    return out
