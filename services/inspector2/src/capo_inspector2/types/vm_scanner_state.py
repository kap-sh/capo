"""Generated from Smithy shape ``com.amazonaws.inspector2#VMScannerState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.date_time_timestamp
    import capo_inspector2.types.vm_scanner_status


class VMScannerState(TypedDict, closed=True):
    activated: NotRequired["bool"]
    """<p>Whether the VM scanner is activated.</p>"""
    activated_at: NotRequired[
        "capo_inspector2.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The date and time the VM scanner was activated.</p>"""
    status: NotRequired["capo_inspector2.types.vm_scanner_status.VMScannerStatus"]
    """<p>The status of the VM scanner.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VMScannerState:
    out: VMScannerState = {}  # type: ignore[typeddict-item]
    if data.get("activated") is not None:
        out["activated"] = data["activated"]
    if data.get("activatedAt") is not None:
        import capo_inspector2.types.date_time_timestamp

        out["activated_at"] = (
            capo_inspector2.types.date_time_timestamp._deserialize_json(
                data["activatedAt"]
            )
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
