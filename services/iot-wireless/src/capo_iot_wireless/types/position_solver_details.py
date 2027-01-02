"""Generated from Smithy shape ``com.amazonaws.iotwireless#PositionSolverDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.semtech_gnss_detail


class PositionSolverDetails(TypedDict, closed=True):
    semtech_gnss: NotRequired[
        "capo_iot_wireless.types.semtech_gnss_detail.SemtechGnssDetail"
    ]
    """<p>The Semtech GNSS solver object details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PositionSolverDetails:
    out: PositionSolverDetails = {}  # type: ignore[typeddict-item]
    if data.get("SemtechGnss") is not None:
        import capo_iot_wireless.types.semtech_gnss_detail

        out["semtech_gnss"] = (
            capo_iot_wireless.types.semtech_gnss_detail._deserialize_json(
                data["SemtechGnss"]
            )
        )
    return out
