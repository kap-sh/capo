"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ExportSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.export_summary

ExportSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.export_summary.ExportSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExportSummaryList:
    import capo_lex_models_v2.types.export_summary

    out: ExportSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.export_summary._deserialize_json(item))
    return out
