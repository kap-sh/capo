"""Generated from Smithy shape ``com.amazonaws.groundstation#MaintenanceReservationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.maintenance_type


class MaintenanceReservationDetails(TypedDict, closed=True):
    maintenance_type: "capo_groundstation.types.maintenance_type.MaintenanceType"
    """<p>Type of maintenance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MaintenanceReservationDetails:
    out: MaintenanceReservationDetails = {}  # type: ignore[typeddict-item]
    if data.get("maintenanceType") is not None:
        import capo_groundstation.types.maintenance_type

        out["maintenance_type"] = (
            capo_groundstation.types.maintenance_type._deserialize_json(
                data["maintenanceType"]
            )
        )
    else:
        import typing

        out["maintenance_type"] = typing.cast(
            "capo_groundstation.types.maintenance_type.MaintenanceType", ""
        )
    return out
