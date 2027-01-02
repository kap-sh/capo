"""Generated from Smithy shape ``com.amazonaws.iotwireless#SemtechGnssConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.position_configuration_fec
    import capo_iot_wireless.types.position_configuration_status


class SemtechGnssConfiguration(TypedDict, closed=True):
    status: "capo_iot_wireless.types.position_configuration_status.PositionConfigurationStatus"
    """<p>The status indicating whether the solver is enabled.</p>"""
    fec: "capo_iot_wireless.types.position_configuration_fec.PositionConfigurationFec"
    """<p>Whether forward error correction is enabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SemtechGnssConfiguration) -> dict:
    out: dict = {}
    import capo_iot_wireless.types.position_configuration_status

    out["Status"] = (
        capo_iot_wireless.types.position_configuration_status._serialize_json(
            value["status"]
        )
    )
    import capo_iot_wireless.types.position_configuration_fec

    out["Fec"] = capo_iot_wireless.types.position_configuration_fec._serialize_json(
        value["fec"]
    )
    return out
