"""Generated from Smithy shape ``com.amazonaws.neptunedata#GetMLModelTransformJobOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.ml_resource_definition
    import capo_neptunedata.types.models


class GetMLModelTransformJobOutput(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>The status of the model-transform job.</p>"""
    id: NotRequired["str"]
    """<p>The unique identifier of the model-transform job to be retrieved.</p>"""
    base_processing_job: NotRequired[
        "capo_neptunedata.types.ml_resource_definition.MlResourceDefinition"
    ]
    """<p>The base data processing job.</p>"""
    remote_model_transform_job: NotRequired[
        "capo_neptunedata.types.ml_resource_definition.MlResourceDefinition"
    ]
    """<p>The remote model transform job.</p>"""
    models: NotRequired["capo_neptunedata.types.models.Models"]
    """<p>A list of the configuration information for the models being used.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMLModelTransformJobOutput:
    out: GetMLModelTransformJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("baseProcessingJob") is not None:
        import capo_neptunedata.types.ml_resource_definition

        out["base_processing_job"] = (
            capo_neptunedata.types.ml_resource_definition._deserialize_json(
                data["baseProcessingJob"]
            )
        )
    if data.get("remoteModelTransformJob") is not None:
        import capo_neptunedata.types.ml_resource_definition

        out["remote_model_transform_job"] = (
            capo_neptunedata.types.ml_resource_definition._deserialize_json(
                data["remoteModelTransformJob"]
            )
        )
    if data.get("models") is not None:
        import capo_neptunedata.types.models

        out["models"] = capo_neptunedata.types.models._deserialize_json(data["models"])
    return out
