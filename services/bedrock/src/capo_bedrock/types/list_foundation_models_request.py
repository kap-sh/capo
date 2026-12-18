"""Generated from Smithy shape ``com.amazonaws.bedrock#ListFoundationModelsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.inference_type
    import capo_bedrock.types.model_customization
    import capo_bedrock.types.model_modality
    import capo_bedrock.types.project_identifier
    import capo_bedrock.types.provider


class ListFoundationModelsRequest(TypedDict, closed=True):
    by_provider: NotRequired["capo_bedrock.types.provider.Provider"]
    """<p>Return models belonging to the model provider that you specify.</p>"""
    by_customization_type: NotRequired[
        "capo_bedrock.types.model_customization.ModelCustomization"
    ]
    """<p>Return models that support the customization type that you specify. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html">Custom models</a> in the <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html">Amazon Bedrock User Guide</a>.</p>"""
    by_output_modality: NotRequired["capo_bedrock.types.model_modality.ModelModality"]
    """<p>Return models that support the output modality that you specify.</p>"""
    by_inference_type: NotRequired["capo_bedrock.types.inference_type.InferenceType"]
    """<p>Return models that support the inference type that you specify. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html">Provisioned Throughput</a> in the <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html">Amazon Bedrock User Guide</a>.</p>"""
    project_identifier: NotRequired[
        "capo_bedrock.types.project_identifier.ProjectIdentifier"
    ]
    """<p>The ID or Amazon Resource Name (ARN) of a project. Amazon Bedrock uses the project's trusted access program participation when determining which models to return. The project must belong to your account in the same AWS Region and partition as the request.</p> <p>If you omit this parameter or specify <code>default</code>, Amazon Bedrock uses your account's participation, including organization inheritance. A project that doesn't exist or is archived causes a <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListFoundationModelsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListFoundationModelsRequest:
    out: ListFoundationModelsRequest = {}  # type: ignore[typeddict-item]
    if data.get("byProvider") is not None:
        out["by_provider"] = data["byProvider"]
    if data.get("byCustomizationType") is not None:
        import capo_bedrock.types.model_customization

        out["by_customization_type"] = (
            capo_bedrock.types.model_customization.deserialize_json(
                data["byCustomizationType"]
            )
        )
    if data.get("byOutputModality") is not None:
        import capo_bedrock.types.model_modality

        out["by_output_modality"] = capo_bedrock.types.model_modality.deserialize_json(
            data["byOutputModality"]
        )
    if data.get("byInferenceType") is not None:
        import capo_bedrock.types.inference_type

        out["by_inference_type"] = capo_bedrock.types.inference_type.deserialize_json(
            data["byInferenceType"]
        )
    if data.get("projectIdentifier") is not None:
        out["project_identifier"] = data["projectIdentifier"]
    return out
