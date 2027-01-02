"""Generated from Smithy shape ``com.amazonaws.ec2#CancelCapacityReservationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.apply_cancellation_charges
    import capo_ec2.types.boolean
    import capo_ec2.types.capacity_reservation_cancellation_quote_id
    import capo_ec2.types.capacity_reservation_id


class CancelCapacityReservationRequest(TypedDict, closed=True):
    capacity_reservation_id: NotRequired[
        "capo_ec2.types.capacity_reservation_id.CapacityReservationId"
    ]
    """<p>The ID of the Capacity Reservation to be cancelled.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    apply_cancellation_charges: NotRequired[
        "capo_ec2.types.apply_cancellation_charges.ApplyCancellationCharges"
    ]
    """<p>Specifies the cancellation charge type to apply when cancelling a future-dated Capacity Reservation during its commitment duration. Possible values include <code>commitment-wind-down</code>, which continues billing for the remaining commitment duration without delivering capacity.</p>"""
    quote_id: NotRequired[
        "capo_ec2.types.capacity_reservation_cancellation_quote_id.CapacityReservationCancellationQuoteId"
    ]
    """<p>The ID of the cancellation quote to use for the cancellation. You can generate a cancellation quote by using the <code>CreateCapacityReservationCancellationQuote</code> action. The cancellation quote must be in an <code>active</code> state.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CancelCapacityReservationRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "capacity_reservation_id" in value:
        pairs.append(
            (
                f"{key_prefix}CapacityReservationId",
                str(value["capacity_reservation_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "apply_cancellation_charges" in value:
        import capo_ec2.types.apply_cancellation_charges

        capo_ec2.types.apply_cancellation_charges._serialize_ec2_query(
            value["apply_cancellation_charges"],
            pairs,
            f"{key_prefix}ApplyCancellationCharges",
        )
    if "quote_id" in value:
        pairs.append((f"{key_prefix}QuoteId", str(value["quote_id"])))
