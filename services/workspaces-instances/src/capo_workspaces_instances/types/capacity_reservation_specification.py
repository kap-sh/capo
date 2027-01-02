"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#CapacityReservationSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_instances.types.capacity_reservation_preference_enum
    import capo_workspaces_instances.types.capacity_reservation_target


class CapacityReservationSpecification(TypedDict, closed=True):
    capacity_reservation_preference: NotRequired[
        "capo_workspaces_instances.types.capacity_reservation_preference_enum.CapacityReservationPreferenceEnum"
    ]
    """<p>Preference for using capacity reservation.</p>"""
    capacity_reservation_target: NotRequired[
        "capo_workspaces_instances.types.capacity_reservation_target.CapacityReservationTarget"
    ]
    """<p>Specific capacity reservation target.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CapacityReservationSpecification) -> dict:
    out: dict = {}
    if "capacity_reservation_preference" in value:
        import capo_workspaces_instances.types.capacity_reservation_preference_enum

        out["CapacityReservationPreference"] = (
            capo_workspaces_instances.types.capacity_reservation_preference_enum._serialize_aws_json_1_0(
                value["capacity_reservation_preference"]
            )
        )
    if "capacity_reservation_target" in value:
        import capo_workspaces_instances.types.capacity_reservation_target

        out["CapacityReservationTarget"] = (
            capo_workspaces_instances.types.capacity_reservation_target._serialize_aws_json_1_0(
                value["capacity_reservation_target"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CapacityReservationSpecification) -> dict:
    out: dict = {}
    if "capacity_reservation_preference" in value:
        import capo_workspaces_instances.types.capacity_reservation_preference_enum

        out["CapacityReservationPreference"] = (
            capo_workspaces_instances.types.capacity_reservation_preference_enum._serialize_cbor(
                value["capacity_reservation_preference"]
            )
        )
    if "capacity_reservation_target" in value:
        import capo_workspaces_instances.types.capacity_reservation_target

        out["CapacityReservationTarget"] = (
            capo_workspaces_instances.types.capacity_reservation_target._serialize_cbor(
                value["capacity_reservation_target"]
            )
        )
    return out
