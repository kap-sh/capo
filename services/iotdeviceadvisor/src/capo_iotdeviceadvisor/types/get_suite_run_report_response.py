"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#GetSuiteRunReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.qualification_report_download_url


class GetSuiteRunReportResponse(TypedDict, closed=True):
    qualification_report_download_url: NotRequired[
        "capo_iotdeviceadvisor.types.qualification_report_download_url.QualificationReportDownloadUrl"
    ]
    """<p>Download URL of the qualification report.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSuiteRunReportResponse:
    out: GetSuiteRunReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("qualificationReportDownloadUrl") is not None:
        out["qualification_report_download_url"] = data[
            "qualificationReportDownloadUrl"
        ]
    return out
