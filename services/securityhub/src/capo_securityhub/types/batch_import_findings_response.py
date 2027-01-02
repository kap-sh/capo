"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchImportFindingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.import_findings_error_list
    import capo_securityhub.types.integer


class BatchImportFindingsResponse(TypedDict, closed=True):
    failed_count: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings that failed to import.</p>"""
    success_count: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings that were successfully imported.</p>"""
    failed_findings: NotRequired[
        "capo_securityhub.types.import_findings_error_list.ImportFindingsErrorList"
    ]
    """<p>The list of findings that failed to import.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchImportFindingsResponse:
    out: BatchImportFindingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FailedCount") is not None:
        out["failed_count"] = data["FailedCount"]
    if data.get("SuccessCount") is not None:
        out["success_count"] = data["SuccessCount"]
    if data.get("FailedFindings") is not None:
        import capo_securityhub.types.import_findings_error_list

        out["failed_findings"] = (
            capo_securityhub.types.import_findings_error_list._deserialize_json(
                data["FailedFindings"]
            )
        )
    return out
