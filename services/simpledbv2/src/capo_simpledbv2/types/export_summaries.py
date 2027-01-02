"""Generated from Smithy shape ``com.amazonaws.simpledbv2#ExportSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_simpledbv2.types.export_summary

ExportSummaries: TypeAlias = list["capo_simpledbv2.types.export_summary.ExportSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExportSummaries:
    import capo_simpledbv2.types.export_summary

    out: ExportSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_simpledbv2.types.export_summary._deserialize_json(item))
    return out
