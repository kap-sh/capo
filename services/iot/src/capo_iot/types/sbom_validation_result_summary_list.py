"""Generated from Smithy shape ``com.amazonaws.iot#SbomValidationResultSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.sbom_validation_result_summary

SbomValidationResultSummaryList: TypeAlias = list[
    "capo_iot.types.sbom_validation_result_summary.SbomValidationResultSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SbomValidationResultSummaryList:
    import capo_iot.types.sbom_validation_result_summary

    out: SbomValidationResultSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot.types.sbom_validation_result_summary._deserialize_json(item)
        )
    return out
