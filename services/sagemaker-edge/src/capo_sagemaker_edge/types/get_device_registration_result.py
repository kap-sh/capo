"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#GetDeviceRegistrationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_edge.types.cache_ttl_seconds
    import capo_sagemaker_edge.types.device_registration


class GetDeviceRegistrationResult(TypedDict, closed=True):
    device_registration: NotRequired[
        "capo_sagemaker_edge.types.device_registration.DeviceRegistration"
    ]
    """<p>Describes if the device is currently registered with SageMaker Edge Manager.</p>"""
    cache_ttl: NotRequired[
        "capo_sagemaker_edge.types.cache_ttl_seconds.CacheTTLSeconds"
    ]
    """<p>The amount of time, in seconds, that the registration status is stored on the device’s cache before it is refreshed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDeviceRegistrationResult:
    out: GetDeviceRegistrationResult = {}  # type: ignore[typeddict-item]
    if data.get("DeviceRegistration") is not None:
        out["device_registration"] = data["DeviceRegistration"]
    if data.get("CacheTTL") is not None:
        out["cache_ttl"] = data["CacheTTL"]
    return out
