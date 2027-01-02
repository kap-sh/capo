"""Generated from Smithy shape ``com.amazonaws.licensemanager#DeleteLicenseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.iso8601_date_time
    import capo_license_manager.types.license_deletion_status


class DeleteLicenseResponse(TypedDict, closed=True):
    status: NotRequired[
        "capo_license_manager.types.license_deletion_status.LicenseDeletionStatus"
    ]
    """<p>License status.</p>"""
    deletion_date: NotRequired[
        "capo_license_manager.types.iso8601_date_time.ISO8601DateTime"
    ]
    """<p>Date when the license is deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteLicenseResponse:
    out: DeleteLicenseResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_license_manager.types.license_deletion_status

        out["status"] = (
            capo_license_manager.types.license_deletion_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("DeletionDate") is not None:
        out["deletion_date"] = data["DeletionDate"]
    return out
