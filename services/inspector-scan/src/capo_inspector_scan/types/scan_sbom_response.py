"""Generated from Smithy shape ``com.amazonaws.inspectorscan#ScanSbomResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector_scan.types.sbom


class ScanSbomResponse(TypedDict, closed=True):
    sbom: NotRequired["capo_inspector_scan.types.sbom.Sbom"]
    """<p>The vulnerability report for the scanned SBOM.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScanSbomResponse:
    out: ScanSbomResponse = {}  # type: ignore[typeddict-item]
    if data.get("sbom") is not None:
        out["sbom"] = data["sbom"]
    return out
