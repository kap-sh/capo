"""Generated from Smithy shape ``com.amazonaws.osis#GetPipelineBlueprintResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.pipeline_blueprint
    import capo_osis.types.string


class GetPipelineBlueprintResponse(TypedDict, closed=True):
    blueprint: NotRequired["capo_osis.types.pipeline_blueprint.PipelineBlueprint"]
    """<p>The requested blueprint in YAML format.</p>"""
    format: NotRequired["capo_osis.types.string.String"]
    """<p>The format of the blueprint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPipelineBlueprintResponse:
    out: GetPipelineBlueprintResponse = {}  # type: ignore[typeddict-item]
    if data.get("Blueprint") is not None:
        import capo_osis.types.pipeline_blueprint

        out["blueprint"] = capo_osis.types.pipeline_blueprint._deserialize_json(
            data["Blueprint"]
        )
    if data.get("Format") is not None:
        out["format"] = data["Format"]
    return out
