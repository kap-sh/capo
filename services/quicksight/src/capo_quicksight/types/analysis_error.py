"""Generated from Smithy shape ``com.amazonaws.quicksight#AnalysisError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.analysis_error_type
    import capo_quicksight.types.entity_list
    import capo_quicksight.types.non_empty_string


class AnalysisError(TypedDict, closed=True):
    type: NotRequired["capo_quicksight.types.analysis_error_type.AnalysisErrorType"]
    """<p>The type of the analysis error.</p>"""
    message: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p>The message associated with the analysis error.</p>"""
    violated_entities: NotRequired["capo_quicksight.types.entity_list.EntityList"]
    """<p>Lists the violated entities that caused the analysis error</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalysisError:
    out: AnalysisError = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_quicksight.types.analysis_error_type

        out["type"] = capo_quicksight.types.analysis_error_type._deserialize_json(
            data["Type"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ViolatedEntities") is not None:
        import capo_quicksight.types.entity_list

        out["violated_entities"] = capo_quicksight.types.entity_list._deserialize_json(
            data["ViolatedEntities"]
        )
    return out
