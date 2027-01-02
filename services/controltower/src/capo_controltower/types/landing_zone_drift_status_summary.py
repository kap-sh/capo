"""Generated from Smithy shape ``com.amazonaws.controltower#LandingZoneDriftStatusSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.landing_zone_drift_status


class LandingZoneDriftStatusSummary(TypedDict, closed=True):
    status: NotRequired[
        "capo_controltower.types.landing_zone_drift_status.LandingZoneDriftStatus"
    ]
    """<p>The drift status of the landing zone. </p> <p>Valid values:</p> <ul> <li> <p> <code>DRIFTED</code>: The landing zone deployed in this configuration does not match the configuration that Amazon Web Services Control Tower expected. </p> </li> <li> <p> <code>IN_SYNC</code>: The landing zone deployed in this configuration matches the configuration that Amazon Web Services Control Tower expected. </p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LandingZoneDriftStatusSummary:
    out: LandingZoneDriftStatusSummary = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_controltower.types.landing_zone_drift_status

        out["status"] = (
            capo_controltower.types.landing_zone_drift_status._deserialize_json(
                data["status"]
            )
        )
    return out
