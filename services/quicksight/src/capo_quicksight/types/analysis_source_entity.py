"""Generated from Smithy shape ``com.amazonaws.quicksight#AnalysisSourceEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.analysis_source_template


class AnalysisSourceEntity(TypedDict, closed=True):
    source_template: NotRequired[
        "capo_quicksight.types.analysis_source_template.AnalysisSourceTemplate"
    ]
    """<p>The source template for the source entity of the analysis.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalysisSourceEntity) -> dict:
    out: dict = {}
    if "source_template" in value:
        import capo_quicksight.types.analysis_source_template

        out["SourceTemplate"] = (
            capo_quicksight.types.analysis_source_template._serialize_json(
                value["source_template"]
            )
        )
    return out
