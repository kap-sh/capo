"""Generated from Smithy shape ``com.amazonaws.transcribe#UpdateLanguageModelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.date_time
    import capo_transcribe.types.model_name
    import capo_transcribe.types.model_status


class UpdateLanguageModelResponse(TypedDict, closed=True):
    model_name: NotRequired["capo_transcribe.types.model_name.ModelName"]
    """<p>The name of the custom language model that was updated.</p>"""
    model_status: NotRequired["capo_transcribe.types.model_status.ModelStatus"]
    """<p>The status of the specified custom language model.</p>"""
    last_modified_time: NotRequired["capo_transcribe.types.date_time.DateTime"]
    """<p>The date and time the specified custom language model was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateLanguageModelResponse:
    out: UpdateLanguageModelResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("ModelStatus") is not None:
        import capo_transcribe.types.model_status

        out["model_status"] = (
            capo_transcribe.types.model_status._deserialize_aws_json_1_1(
                data["ModelStatus"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_transcribe.types.date_time

        out["last_modified_time"] = (
            capo_transcribe.types.date_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateLanguageModelResponse:
    out: UpdateLanguageModelResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("ModelStatus") is not None:
        import capo_transcribe.types.model_status

        out["model_status"] = capo_transcribe.types.model_status._deserialize_cbor(
            data["ModelStatus"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_transcribe.types.date_time

        out["last_modified_time"] = capo_transcribe.types.date_time._deserialize_cbor(
            data["LastModifiedTime"]
        )
    return out
