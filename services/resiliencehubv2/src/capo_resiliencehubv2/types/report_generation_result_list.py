"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ReportGenerationResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.report_generation_result

ReportGenerationResultList: TypeAlias = list[
    "capo_resiliencehubv2.types.report_generation_result.ReportGenerationResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReportGenerationResultList:
    import capo_resiliencehubv2.types.report_generation_result

    out: ReportGenerationResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.report_generation_result._deserialize_json(item)
        )
    return out
