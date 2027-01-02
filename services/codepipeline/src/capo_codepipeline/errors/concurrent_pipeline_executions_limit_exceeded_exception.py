"""Generated from Smithy shape ``com.amazonaws.codepipeline#ConcurrentPipelineExecutionsLimitExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_codepipeline.errors import ServiceError

if TYPE_CHECKING:
    import capo_codepipeline.types.message


class ConcurrentPipelineExecutionsLimitExceededException_(TypedDict, closed=True):
    message: NotRequired["capo_codepipeline.types.message.Message"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ConcurrentPipelineExecutionsLimitExceededException_:
    out: ConcurrentPipelineExecutionsLimitExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(
    data: dict,
) -> ConcurrentPipelineExecutionsLimitExceededException_:
    out: ConcurrentPipelineExecutionsLimitExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ConcurrentPipelineExecutionsLimitExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.codepipeline#ConcurrentPipelineExecutionsLimitExceededException``."""

    code: str | None = "ConcurrentPipelineExecutionsLimitExceededException"

    def __init__(
        self,
        data: ConcurrentPipelineExecutionsLimitExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ConcurrentPipelineExecutionsLimitExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConcurrentPipelineExecutionsLimitExceededException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConcurrentPipelineExecutionsLimitExceededException":
        return cls(_deserialize_cbor(data), message, response=response)
