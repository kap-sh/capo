"""Generated from Smithy shape ``com.amazonaws.licensemanager#GetLicenseManagerReportGeneratorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.report_generator


class GetLicenseManagerReportGeneratorResponse(TypedDict, closed=True):
    report_generator: NotRequired[
        "capo_license_manager.types.report_generator.ReportGenerator"
    ]
    """<p>A report generator that creates periodic reports about your license configurations.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLicenseManagerReportGeneratorResponse:
    out: GetLicenseManagerReportGeneratorResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReportGenerator") is not None:
        import capo_license_manager.types.report_generator

        out["report_generator"] = (
            capo_license_manager.types.report_generator._deserialize_aws_json_1_1(
                data["ReportGenerator"]
            )
        )
    return out
