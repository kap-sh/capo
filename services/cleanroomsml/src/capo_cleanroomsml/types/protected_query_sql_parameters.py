"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#ProtectedQuerySQLParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.analysis_template_arn
    import capo_cleanroomsml.types.parameter_map


class ProtectedQuerySQLParameters(TypedDict, closed=True):
    query_string: NotRequired["str"]
    """<p>The query string to be submitted.</p>"""
    analysis_template_arn: NotRequired[
        "capo_cleanroomsml.types.analysis_template_arn.AnalysisTemplateArn"
    ]
    """<p>The Amazon Resource Name (ARN) associated with the analysis template within a collaboration.</p>"""
    parameters: NotRequired["capo_cleanroomsml.types.parameter_map.ParameterMap"]
    """<p>The protected query SQL parameters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProtectedQuerySQLParameters) -> dict:
    out: dict = {}
    if "query_string" in value:
        out["queryString"] = value["query_string"]
    if "analysis_template_arn" in value:
        out["analysisTemplateArn"] = value["analysis_template_arn"]
    if "parameters" in value:
        import capo_cleanroomsml.types.parameter_map

        out["parameters"] = capo_cleanroomsml.types.parameter_map._serialize_json(
            value["parameters"]
        )
    return out


def _deserialize_json(data: dict) -> ProtectedQuerySQLParameters:
    out: ProtectedQuerySQLParameters = {}  # type: ignore[typeddict-item]
    if data.get("queryString") is not None:
        out["query_string"] = data["queryString"]
    if data.get("analysisTemplateArn") is not None:
        out["analysis_template_arn"] = data["analysisTemplateArn"]
    if data.get("parameters") is not None:
        import capo_cleanroomsml.types.parameter_map

        out["parameters"] = capo_cleanroomsml.types.parameter_map._deserialize_json(
            data["parameters"]
        )
    return out
