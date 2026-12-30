"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#AntipatternReportResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.antipattern_report_result

AntipatternReportResultList: TypeAlias = list[
    "capo_migrationhubstrategy.types.antipattern_report_result.AntipatternReportResult"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AntipatternReportResultList:
    import capo_migrationhubstrategy.types.antipattern_report_result

    out: AntipatternReportResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.antipattern_report_result.deserialize_json(
                item
            )
        )
    return out
