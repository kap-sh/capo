"""Generated from Smithy shape ``com.amazonaws.panorama#DeviceJobConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.ota_job_config


class DeviceJobConfig(TypedDict, closed=True):
    ota_job_config: NotRequired["capo_panorama.types.ota_job_config.OTAJobConfig"]
    """<p>A configuration for an over-the-air (OTA) upgrade. Required for OTA jobs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeviceJobConfig) -> dict:
    out: dict = {}
    if "ota_job_config" in value:
        import capo_panorama.types.ota_job_config

        out["OTAJobConfig"] = capo_panorama.types.ota_job_config._serialize_json(
            value["ota_job_config"]
        )
    return out
