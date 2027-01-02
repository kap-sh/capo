"""Generated from Smithy shape ``com.amazonaws.frauddetector#ExternalModelSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.model_source
    import capo_frauddetector.types.string


class ExternalModelSummary(TypedDict, closed=True):
    model_endpoint: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The endpoint of the Amazon SageMaker model.</p>"""
    model_source: NotRequired["capo_frauddetector.types.model_source.ModelSource"]
    """<p>The source of the model.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExternalModelSummary:
    out: ExternalModelSummary = {}  # type: ignore[typeddict-item]
    if data.get("modelEndpoint") is not None:
        out["model_endpoint"] = data["modelEndpoint"]
    if data.get("modelSource") is not None:
        import capo_frauddetector.types.model_source

        out["model_source"] = (
            capo_frauddetector.types.model_source._deserialize_aws_json_1_1(
                data["modelSource"]
            )
        )
    return out
