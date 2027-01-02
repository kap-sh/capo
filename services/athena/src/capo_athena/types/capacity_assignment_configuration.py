"""Generated from Smithy shape ``com.amazonaws.athena#CapacityAssignmentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.capacity_assignments_list
    import capo_athena.types.capacity_reservation_name


class CapacityAssignmentConfiguration(TypedDict, closed=True):
    capacity_reservation_name: NotRequired[
        "capo_athena.types.capacity_reservation_name.CapacityReservationName"
    ]
    """<p>The name of the reservation that the capacity assignment configuration is for.</p>"""
    capacity_assignments: NotRequired[
        "capo_athena.types.capacity_assignments_list.CapacityAssignmentsList"
    ]
    """<p>The list of assignments that make up the capacity assignment configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CapacityAssignmentConfiguration:
    out: CapacityAssignmentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CapacityReservationName") is not None:
        out["capacity_reservation_name"] = data["CapacityReservationName"]
    if data.get("CapacityAssignments") is not None:
        import capo_athena.types.capacity_assignments_list

        out["capacity_assignments"] = (
            capo_athena.types.capacity_assignments_list._deserialize_json(
                data["CapacityAssignments"]
            )
        )
    return out
