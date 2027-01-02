"""Generated from Smithy shape ``com.amazonaws.licensemanager#CreateLicenseVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.arn
    import capo_license_manager.types.license_status
    import capo_license_manager.types.string


class CreateLicenseVersionResponse(TypedDict, closed=True):
    license_arn: NotRequired["capo_license_manager.types.arn.Arn"]
    """<p>License ARN.</p>"""
    version: NotRequired["capo_license_manager.types.string.String"]
    """<p>New version of the license.</p>"""
    status: NotRequired["capo_license_manager.types.license_status.LicenseStatus"]
    """<p>License status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateLicenseVersionResponse:
    out: CreateLicenseVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseArn") is not None:
        out["license_arn"] = data["LicenseArn"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("Status") is not None:
        import capo_license_manager.types.license_status

        out["status"] = (
            capo_license_manager.types.license_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out
