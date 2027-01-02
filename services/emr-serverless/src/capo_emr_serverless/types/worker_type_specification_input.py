"""Generated from Smithy shape ``com.amazonaws.emrserverless#WorkerTypeSpecificationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_serverless.types.image_configuration_input


class WorkerTypeSpecificationInput(TypedDict, closed=True):
    image_configuration: NotRequired[
        "capo_emr_serverless.types.image_configuration_input.ImageConfigurationInput"
    ]
    """<p>The image configuration for a worker type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkerTypeSpecificationInput) -> dict:
    out: dict = {}
    if "image_configuration" in value:
        import capo_emr_serverless.types.image_configuration_input

        out["imageConfiguration"] = (
            capo_emr_serverless.types.image_configuration_input._serialize_json(
                value["image_configuration"]
            )
        )
    return out
