"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#GetTestExecutionArtifactsUrlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.presigned_s3_url


class GetTestExecutionArtifactsUrlResponse(TypedDict, closed=True):
    test_execution_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the completed test execution.</p>"""
    download_artifacts_url: NotRequired[
        "capo_lex_models_v2.types.presigned_s3_url.PresignedS3Url"
    ]
    """<p>The pre-signed Amazon S3 URL to download completed test execution.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTestExecutionArtifactsUrlResponse:
    out: GetTestExecutionArtifactsUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("testExecutionId") is not None:
        out["test_execution_id"] = data["testExecutionId"]
    if data.get("downloadArtifactsUrl") is not None:
        out["download_artifacts_url"] = data["downloadArtifactsUrl"]
    return out
