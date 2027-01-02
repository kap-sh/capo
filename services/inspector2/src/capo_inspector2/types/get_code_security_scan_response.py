"""Generated from Smithy shape ``com.amazonaws.inspector2#GetCodeSecurityScanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_inspector2.types.code_scan_status
    import capo_inspector2.types.code_security_resource
    import capo_inspector2.types.code_security_uuid


class GetCodeSecurityScanResponse(TypedDict, closed=True):
    scan_id: NotRequired["capo_inspector2.types.code_security_uuid.CodeSecurityUuid"]
    """<p>The unique identifier of the scan.</p>"""
    resource: NotRequired[
        "capo_inspector2.types.code_security_resource.CodeSecurityResource"
    ]
    """<p>The resource identifier for the code repository that was scanned.</p>"""
    account_id: NotRequired["str"]
    """<p>The Amazon Web Services account ID associated with the scan.</p>"""
    status: NotRequired["capo_inspector2.types.code_scan_status.CodeScanStatus"]
    """<p>The current status of the scan.</p>"""
    status_reason: NotRequired["str"]
    """<p>The reason for the current status of the scan.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the scan was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the scan was last updated.</p>"""
    last_commit_id: NotRequired["str"]
    """<p>The identifier of the last commit that was scanned. This is only returned if the scan was successful or skipped.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCodeSecurityScanResponse:
    out: GetCodeSecurityScanResponse = {}  # type: ignore[typeddict-item]
    if data.get("scanId") is not None:
        out["scan_id"] = data["scanId"]
    if data.get("resource") is not None:
        import capo_inspector2.types.code_security_resource

        out["resource"] = (
            capo_inspector2.types.code_security_resource._deserialize_json(
                data["resource"]
            )
        )
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("status") is not None:
        import capo_inspector2.types.code_scan_status

        out["status"] = capo_inspector2.types.code_scan_status._deserialize_json(
            data["status"]
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("createdAt") is not None:
        import capo_inspector2.types._prelude.timestamp

        out["created_at"] = capo_inspector2.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_inspector2.types._prelude.timestamp

        out["updated_at"] = capo_inspector2.types._prelude.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("lastCommitId") is not None:
        out["last_commit_id"] = data["lastCommitId"]
    return out
