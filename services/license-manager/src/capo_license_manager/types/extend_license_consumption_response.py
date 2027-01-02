"""Generated from Smithy shape ``com.amazonaws.licensemanager#ExtendLicenseConsumptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.iso8601_date_time
    import capo_license_manager.types.string


class ExtendLicenseConsumptionResponse(TypedDict, closed=True):
    license_consumption_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>License consumption token.</p>"""
    expiration: NotRequired[
        "capo_license_manager.types.iso8601_date_time.ISO8601DateTime"
    ]
    """<p>Date and time at which the license consumption expires.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExtendLicenseConsumptionResponse:
    out: ExtendLicenseConsumptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseConsumptionToken") is not None:
        out["license_consumption_token"] = data["LicenseConsumptionToken"]
    if data.get("Expiration") is not None:
        out["expiration"] = data["Expiration"]
    return out
