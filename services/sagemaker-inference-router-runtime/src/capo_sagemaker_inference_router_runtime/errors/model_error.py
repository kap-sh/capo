"""Generated from Smithy shape ``com.amazonaws.sagemakerinferencerouterruntime#ModelError``."""

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sagemaker_inference_router_runtime.errors import ServiceError


class ModelError_(TypedDict, closed=True):
    message: NotRequired["str"]
    """<p>A message that describes the error.</p>"""
    original_status_code: NotRequired["int"]
    """<p>The HTTP status code that the model container returned.</p>"""
    original_message: NotRequired["str"]
    """<p>The error message that the model container returned.</p>"""
    log_stream_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the Amazon CloudWatch log stream for the destination that served the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ModelError_:
    out: ModelError_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("OriginalStatusCode") is not None:
        out["original_status_code"] = data["OriginalStatusCode"]
    if data.get("OriginalMessage") is not None:
        out["original_message"] = data["OriginalMessage"]
    if data.get("LogStreamArn") is not None:
        out["log_stream_arn"] = data["LogStreamArn"]
    return out


class ModelError(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sagemakerinferencerouterruntime#ModelError``."""

    code: str | None = "ModelError"

    def __init__(
        self,
        data: ModelError_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ModelError",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ModelError":
        return cls(_deserialize_json(data), message, response=response)
