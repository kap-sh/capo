"""Generated from Smithy shape ``com.amazonaws.licensemanager#DeleteLicenseManagerReportGeneratorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.string


class DeleteLicenseManagerReportGeneratorRequest(TypedDict, closed=True):
    license_manager_report_generator_arn: "capo_license_manager.types.string.String"
    """<p>Amazon Resource Name (ARN) of the report generator to be deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteLicenseManagerReportGeneratorRequest) -> dict:
    out: dict = {}
    out["LicenseManagerReportGeneratorArn"] = value[
        "license_manager_report_generator_arn"
    ]
    return out
