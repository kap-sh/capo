"""Generated from Smithy shape ``com.amazonaws.iotwireless#SemtechGnssDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.position_configuration_fec
    import capo_iot_wireless.types.position_configuration_status
    import capo_iot_wireless.types.position_solver_provider
    import capo_iot_wireless.types.position_solver_type


class SemtechGnssDetail(TypedDict, closed=True):
    provider: NotRequired[
        "capo_iot_wireless.types.position_solver_provider.PositionSolverProvider"
    ]
    """<p>The vendor of the solver object.</p>"""
    type: NotRequired["capo_iot_wireless.types.position_solver_type.PositionSolverType"]
    """<p>The type of positioning solver used.</p>"""
    status: NotRequired[
        "capo_iot_wireless.types.position_configuration_status.PositionConfigurationStatus"
    ]
    """<p>The status indicating whether the solver is enabled.</p>"""
    fec: NotRequired[
        "capo_iot_wireless.types.position_configuration_fec.PositionConfigurationFec"
    ]
    """<p>Whether forward error correction is enabled.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SemtechGnssDetail:
    out: SemtechGnssDetail = {}  # type: ignore[typeddict-item]
    if data.get("Provider") is not None:
        import capo_iot_wireless.types.position_solver_provider

        out["provider"] = (
            capo_iot_wireless.types.position_solver_provider._deserialize_json(
                data["Provider"]
            )
        )
    if data.get("Type") is not None:
        import capo_iot_wireless.types.position_solver_type

        out["type"] = capo_iot_wireless.types.position_solver_type._deserialize_json(
            data["Type"]
        )
    if data.get("Status") is not None:
        import capo_iot_wireless.types.position_configuration_status

        out["status"] = (
            capo_iot_wireless.types.position_configuration_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("Fec") is not None:
        import capo_iot_wireless.types.position_configuration_fec

        out["fec"] = (
            capo_iot_wireless.types.position_configuration_fec._deserialize_json(
                data["Fec"]
            )
        )
    return out
