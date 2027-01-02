"""Generated from Smithy shape ``com.amazonaws.athena#PutCapacityAssignmentConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.capacity_assignments_list
    import capo_athena.types.capacity_reservation_name


class PutCapacityAssignmentConfigurationInput(TypedDict, closed=True):
    capacity_reservation_name: (
        "capo_athena.types.capacity_reservation_name.CapacityReservationName"
    )
    """<p>The name of the capacity reservation to put a capacity assignment configuration for.</p>"""
    capacity_assignments: (
        "capo_athena.types.capacity_assignments_list.CapacityAssignmentsList"
    )
    """<p>The list of assignments for the capacity assignment configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutCapacityAssignmentConfigurationInput) -> dict:
    out: dict = {}
    import capo_athena.types.capacity_assignments_list

    out["CapacityAssignments"] = (
        capo_athena.types.capacity_assignments_list._serialize_json(
            value["capacity_assignments"]
        )
    )
    return out
