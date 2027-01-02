"""Generated from Smithy shape ``com.amazonaws.devicefarm#OfferingTransaction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.date_time
    import capo_device_farm.types.monetary_amount
    import capo_device_farm.types.offering_promotion_identifier
    import capo_device_farm.types.offering_status
    import capo_device_farm.types.transaction_identifier


class OfferingTransaction(TypedDict, closed=True):
    offering_status: NotRequired[
        "capo_device_farm.types.offering_status.OfferingStatus"
    ]
    """<p>The status of an offering transaction.</p>"""
    transaction_id: NotRequired[
        "capo_device_farm.types.transaction_identifier.TransactionIdentifier"
    ]
    """<p>The transaction ID of the offering transaction.</p>"""
    offering_promotion_id: NotRequired[
        "capo_device_farm.types.offering_promotion_identifier.OfferingPromotionIdentifier"
    ]
    """<p>The ID that corresponds to a device offering promotion.</p>"""
    created_on: NotRequired["capo_device_farm.types.date_time.DateTime"]
    """<p>The date on which an offering transaction was created.</p>"""
    cost: NotRequired["capo_device_farm.types.monetary_amount.MonetaryAmount"]
    """<p>The cost of an offering transaction.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OfferingTransaction:
    out: OfferingTransaction = {}  # type: ignore[typeddict-item]
    if data.get("offeringStatus") is not None:
        import capo_device_farm.types.offering_status

        out["offering_status"] = (
            capo_device_farm.types.offering_status._deserialize_aws_json_1_1(
                data["offeringStatus"]
            )
        )
    if data.get("transactionId") is not None:
        out["transaction_id"] = data["transactionId"]
    if data.get("offeringPromotionId") is not None:
        out["offering_promotion_id"] = data["offeringPromotionId"]
    if data.get("createdOn") is not None:
        import capo_device_farm.types.date_time

        out["created_on"] = capo_device_farm.types.date_time._deserialize_aws_json_1_1(
            data["createdOn"]
        )
    if data.get("cost") is not None:
        import capo_device_farm.types.monetary_amount

        out["cost"] = capo_device_farm.types.monetary_amount._deserialize_aws_json_1_1(
            data["cost"]
        )
    return out
