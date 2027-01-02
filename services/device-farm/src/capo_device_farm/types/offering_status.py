"""Generated from Smithy shape ``com.amazonaws.devicefarm#OfferingStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.date_time
    import capo_device_farm.types.integer
    import capo_device_farm.types.offering
    import capo_device_farm.types.offering_transaction_type


class OfferingStatus(TypedDict, closed=True):
    type: NotRequired[
        "capo_device_farm.types.offering_transaction_type.OfferingTransactionType"
    ]
    """<p>The type specified for the offering status.</p>"""
    offering: NotRequired["capo_device_farm.types.offering.Offering"]
    """<p>Represents the metadata of an offering status.</p>"""
    quantity: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of available devices in the offering.</p>"""
    effective_on: NotRequired["capo_device_farm.types.date_time.DateTime"]
    """<p>The date on which the offering is effective.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OfferingStatus:
    out: OfferingStatus = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_device_farm.types.offering_transaction_type

        out["type"] = (
            capo_device_farm.types.offering_transaction_type._deserialize_aws_json_1_1(
                data["type"]
            )
        )
    if data.get("offering") is not None:
        import capo_device_farm.types.offering

        out["offering"] = capo_device_farm.types.offering._deserialize_aws_json_1_1(
            data["offering"]
        )
    if data.get("quantity") is not None:
        out["quantity"] = data["quantity"]
    if data.get("effectiveOn") is not None:
        import capo_device_farm.types.date_time

        out["effective_on"] = (
            capo_device_farm.types.date_time._deserialize_aws_json_1_1(
                data["effectiveOn"]
            )
        )
    return out
