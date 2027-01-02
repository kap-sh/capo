"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#ListScansResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_security.types.next_token
    import capo_codeguru_security.types.scan_summaries


class ListScansResponse(TypedDict, closed=True):
    summaries: NotRequired["capo_codeguru_security.types.scan_summaries.ScanSummaries"]
    """<p>A list of <code>ScanSummary</code> objects with information about all scans in an account.</p>"""
    next_token: NotRequired["capo_codeguru_security.types.next_token.NextToken"]
    """<p>A pagination token. You can use this in future calls to <code>ListScans</code> to continue listing results after the current page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListScansResponse:
    out: ListScansResponse = {}  # type: ignore[typeddict-item]
    if data.get("summaries") is not None:
        import capo_codeguru_security.types.scan_summaries

        out["summaries"] = (
            capo_codeguru_security.types.scan_summaries._deserialize_json(
                data["summaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
