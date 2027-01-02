"""Generated from Smithy shape ``com.amazonaws.licensemanager#GetLicenseUsageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.arn


class GetLicenseUsageRequest(TypedDict, closed=True):
    license_arn: "capo_license_manager.types.arn.Arn"
    """<p>Amazon Resource Name (ARN) of the license.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetLicenseUsageRequest) -> dict:
    out: dict = {}
    out["LicenseArn"] = value["license_arn"]
    return out
