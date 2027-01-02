"""Generated from Smithy shape ``com.amazonaws.applicationcostprofiler#ListReportDefinitionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_applicationcostprofiler.types.report_definition_list
    import capo_applicationcostprofiler.types.token


class ListReportDefinitionsResult(TypedDict, closed=True):
    report_definitions: NotRequired[
        "capo_applicationcostprofiler.types.report_definition_list.ReportDefinitionList"
    ]
    """<p>The retrieved reports.</p>"""
    next_token: NotRequired["capo_applicationcostprofiler.types.token.Token"]
    """<p>The value of the next token, if it exists. Null if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReportDefinitionsResult:
    out: ListReportDefinitionsResult = {}  # type: ignore[typeddict-item]
    if data.get("reportDefinitions") is not None:
        import capo_applicationcostprofiler.types.report_definition_list

        out["report_definitions"] = (
            capo_applicationcostprofiler.types.report_definition_list._deserialize_json(
                data["reportDefinitions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
