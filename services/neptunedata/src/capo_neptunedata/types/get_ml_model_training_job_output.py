"""Generated from Smithy shape ``com.amazonaws.neptunedata#GetMLModelTrainingJobOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.ml_models
    import capo_neptunedata.types.ml_resource_definition


class GetMLModelTrainingJobOutput(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>The status of the model training job.</p>"""
    id: NotRequired["str"]
    """<p>The unique identifier of this model-training job.</p>"""
    processing_job: NotRequired[
        "capo_neptunedata.types.ml_resource_definition.MlResourceDefinition"
    ]
    """<p>The data processing job.</p>"""
    hpo_job: NotRequired[
        "capo_neptunedata.types.ml_resource_definition.MlResourceDefinition"
    ]
    """<p>The HPO job.</p>"""
    model_transform_job: NotRequired[
        "capo_neptunedata.types.ml_resource_definition.MlResourceDefinition"
    ]
    """<p>The model transform job.</p>"""
    ml_models: NotRequired["capo_neptunedata.types.ml_models.MlModels"]
    """<p>A list of the configurations of the ML models being used.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMLModelTrainingJobOutput:
    out: GetMLModelTrainingJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("processingJob") is not None:
        import capo_neptunedata.types.ml_resource_definition

        out["processing_job"] = (
            capo_neptunedata.types.ml_resource_definition._deserialize_json(
                data["processingJob"]
            )
        )
    if data.get("hpoJob") is not None:
        import capo_neptunedata.types.ml_resource_definition

        out["hpo_job"] = (
            capo_neptunedata.types.ml_resource_definition._deserialize_json(
                data["hpoJob"]
            )
        )
    if data.get("modelTransformJob") is not None:
        import capo_neptunedata.types.ml_resource_definition

        out["model_transform_job"] = (
            capo_neptunedata.types.ml_resource_definition._deserialize_json(
                data["modelTransformJob"]
            )
        )
    if data.get("mlModels") is not None:
        import capo_neptunedata.types.ml_models

        out["ml_models"] = capo_neptunedata.types.ml_models._deserialize_json(
            data["mlModels"]
        )
    return out
