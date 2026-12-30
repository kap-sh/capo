"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#ScanSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_security.types.scan_summary

ScanSummaries: TypeAlias = list["capo_codeguru_security.types.scan_summary.ScanSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ScanSummaries:
    import capo_codeguru_security.types.scan_summary

    out: ScanSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeguru_security.types.scan_summary.deserialize_json(item))
    return out
