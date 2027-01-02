"""Generated from Smithy shape ``com.amazonaws.iot#BillingGroupProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.billing_group_description


class BillingGroupProperties(TypedDict, closed=True):
    billing_group_description: NotRequired[
        "capo_iot.types.billing_group_description.BillingGroupDescription"
    ]
    """<p>The description of the billing group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BillingGroupProperties) -> dict:
    out: dict = {}
    if "billing_group_description" in value:
        out["billingGroupDescription"] = value["billing_group_description"]
    return out


def _deserialize_json(data: dict) -> BillingGroupProperties:
    out: BillingGroupProperties = {}  # type: ignore[typeddict-item]
    if data.get("billingGroupDescription") is not None:
        out["billing_group_description"] = data["billingGroupDescription"]
    return out
