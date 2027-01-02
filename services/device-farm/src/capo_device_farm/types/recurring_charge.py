"""Generated from Smithy shape ``com.amazonaws.devicefarm#RecurringCharge``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.monetary_amount
    import capo_device_farm.types.recurring_charge_frequency


class RecurringCharge(TypedDict, closed=True):
    cost: NotRequired["capo_device_farm.types.monetary_amount.MonetaryAmount"]
    """<p>The cost of the recurring charge.</p>"""
    frequency: NotRequired[
        "capo_device_farm.types.recurring_charge_frequency.RecurringChargeFrequency"
    ]
    """<p>The frequency in which charges recur.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RecurringCharge:
    out: RecurringCharge = {}  # type: ignore[typeddict-item]
    if data.get("cost") is not None:
        import capo_device_farm.types.monetary_amount

        out["cost"] = capo_device_farm.types.monetary_amount._deserialize_aws_json_1_1(
            data["cost"]
        )
    if data.get("frequency") is not None:
        import capo_device_farm.types.recurring_charge_frequency

        out["frequency"] = (
            capo_device_farm.types.recurring_charge_frequency._deserialize_aws_json_1_1(
                data["frequency"]
            )
        )
    return out
