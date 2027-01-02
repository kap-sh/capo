"""Generated from Smithy shape ``com.amazonaws.configservice#InvalidRecordingGroupException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_config_service.errors import ServiceError

if TYPE_CHECKING:
    import capo_config_service.types.error_message


class InvalidRecordingGroupException_(TypedDict, closed=True):
    message: NotRequired["capo_config_service.types.error_message.ErrorMessage"]
    """<p>Error executing the command</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InvalidRecordingGroupException_:
    out: InvalidRecordingGroupException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidRecordingGroupException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.configservice#InvalidRecordingGroupException``."""

    code: str | None = "InvalidRecordingGroupException"

    def __init__(
        self,
        data: InvalidRecordingGroupException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidRecordingGroupException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidRecordingGroupException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
