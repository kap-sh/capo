"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#SoftwareInformation``."""

from typing_extensions import NotRequired, TypedDict


class SoftwareInformation(TypedDict, closed=True):
    installed_version: NotRequired["str"]
    """<p>The version of the software currently installed on the device.</p>"""
    installing_version: NotRequired["str"]
    """<p>The version of the software being installed on the device.</p>"""
    install_state: NotRequired["str"]
    """<p>The state of the software that is installed or that is being installed on the device.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SoftwareInformation:
    out: SoftwareInformation = {}  # type: ignore[typeddict-item]
    if data.get("installedVersion") is not None:
        out["installed_version"] = data["installedVersion"]
    if data.get("installingVersion") is not None:
        out["installing_version"] = data["installingVersion"]
    if data.get("installState") is not None:
        out["install_state"] = data["installState"]
    return out
