"""Generated from Smithy shape ``com.amazonaws.sfn#InvalidTracingConfiguration``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sfn.errors import ServiceError

if TYPE_CHECKING:
    import capo_sfn.types.error_message


class InvalidTracingConfiguration_(TypedDict, closed=True):
    message: NotRequired["capo_sfn.types.error_message.ErrorMessage"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InvalidTracingConfiguration_:
    out: InvalidTracingConfiguration_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidTracingConfiguration(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sfn#InvalidTracingConfiguration``."""

    code: str | None = "InvalidTracingConfiguration"

    def __init__(
        self,
        data: InvalidTracingConfiguration_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidTracingConfiguration",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidTracingConfiguration":
        return cls(_deserialize_aws_json_1_0(data), message, response=response)
