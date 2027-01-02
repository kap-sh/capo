"""Generated from Smithy shape ``com.amazonaws.inspector2#StartCodeSecurityScanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.code_scan_status
    import capo_inspector2.types.code_security_uuid


class StartCodeSecurityScanResponse(TypedDict, closed=True):
    scan_id: NotRequired["capo_inspector2.types.code_security_uuid.CodeSecurityUuid"]
    """<p>The unique identifier of the initiated scan.</p>"""
    status: NotRequired["capo_inspector2.types.code_scan_status.CodeScanStatus"]
    """<p>The current status of the initiated scan.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartCodeSecurityScanResponse:
    out: StartCodeSecurityScanResponse = {}  # type: ignore[typeddict-item]
    if data.get("scanId") is not None:
        out["scan_id"] = data["scanId"]
    if data.get("status") is not None:
        import capo_inspector2.types.code_scan_status

        out["status"] = capo_inspector2.types.code_scan_status._deserialize_json(
            data["status"]
        )
    return out
