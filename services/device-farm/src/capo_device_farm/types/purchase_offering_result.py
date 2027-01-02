"""Generated from Smithy shape ``com.amazonaws.devicefarm#PurchaseOfferingResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.offering_transaction


class PurchaseOfferingResult(TypedDict, closed=True):
    offering_transaction: NotRequired[
        "capo_device_farm.types.offering_transaction.OfferingTransaction"
    ]
    """<p>Represents the offering transaction for the purchase result.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PurchaseOfferingResult:
    out: PurchaseOfferingResult = {}  # type: ignore[typeddict-item]
    if data.get("offeringTransaction") is not None:
        import capo_device_farm.types.offering_transaction

        out["offering_transaction"] = (
            capo_device_farm.types.offering_transaction._deserialize_aws_json_1_1(
                data["offeringTransaction"]
            )
        )
    return out
