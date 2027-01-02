"""Generated from Smithy shape ``com.amazonaws.ec2#TargetReservationValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.reservation_value
    import capo_ec2.types.target_configuration


class TargetReservationValue(TypedDict, closed=True):
    reservation_value: NotRequired["capo_ec2.types.reservation_value.ReservationValue"]
    """<p>The total value of the Convertible Reserved Instances that make up the exchange. This is the sum of the list value, remaining upfront price, and additional upfront cost of the exchange.</p>"""
    target_configuration: NotRequired[
        "capo_ec2.types.target_configuration.TargetConfiguration"
    ]
    """<p>The configuration of the Convertible Reserved Instances that make up the exchange.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TargetReservationValue:
    out: TargetReservationValue = {}  # type: ignore[typeddict-item]
    child_reservation_value = el.find("reservationValue")
    if child_reservation_value is not None:
        import capo_ec2.types.reservation_value

        out["reservation_value"] = (
            capo_ec2.types.reservation_value._deserialize_ec2_query(
                child_reservation_value
            )
        )
    child_target_configuration = el.find("targetConfiguration")
    if child_target_configuration is not None:
        import capo_ec2.types.target_configuration

        out["target_configuration"] = (
            capo_ec2.types.target_configuration._deserialize_ec2_query(
                child_target_configuration
            )
        )
    return out
