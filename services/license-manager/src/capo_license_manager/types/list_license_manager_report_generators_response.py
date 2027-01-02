"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListLicenseManagerReportGeneratorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.report_generator_list
    import capo_license_manager.types.string


class ListLicenseManagerReportGeneratorsResponse(TypedDict, closed=True):
    report_generators: NotRequired[
        "capo_license_manager.types.report_generator_list.ReportGeneratorList"
    ]
    """<p>A report generator that creates periodic reports about your license configurations.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListLicenseManagerReportGeneratorsResponse:
    out: ListLicenseManagerReportGeneratorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReportGenerators") is not None:
        import capo_license_manager.types.report_generator_list

        out["report_generators"] = (
            capo_license_manager.types.report_generator_list._deserialize_aws_json_1_1(
                data["ReportGenerators"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
