"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetExternalModelsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.external_model_list
    import capo_frauddetector.types.string


class GetExternalModelsResult(TypedDict, closed=True):
    external_models: NotRequired[
        "capo_frauddetector.types.external_model_list.ExternalModelList"
    ]
    """<p>Gets the Amazon SageMaker models.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next page token to be used in subsequent requests.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetExternalModelsResult:
    out: GetExternalModelsResult = {}  # type: ignore[typeddict-item]
    if data.get("externalModels") is not None:
        import capo_frauddetector.types.external_model_list

        out["external_models"] = (
            capo_frauddetector.types.external_model_list._deserialize_aws_json_1_1(
                data["externalModels"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
