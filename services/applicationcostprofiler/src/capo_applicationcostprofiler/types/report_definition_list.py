"""Generated from Smithy shape ``com.amazonaws.applicationcostprofiler#ReportDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_applicationcostprofiler.types.report_definition

ReportDefinitionList: TypeAlias = list[
    "capo_applicationcostprofiler.types.report_definition.ReportDefinition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReportDefinitionList:
    import capo_applicationcostprofiler.types.report_definition

    out: ReportDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_applicationcostprofiler.types.report_definition._deserialize_json(item)
        )
    return out
