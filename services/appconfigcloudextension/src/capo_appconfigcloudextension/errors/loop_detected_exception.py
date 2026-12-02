"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#LoopDetectedException``."""

import zapros
from typing_extensions import TypedDict

from capo_appconfigcloudextension.errors import ServiceError


class LoopDetectedException_(TypedDict, closed=True):
    message: "str"
    """A description of the error."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LoopDetectedException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> LoopDetectedException_:
    out: LoopDetectedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class LoopDetectedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appconfigcloudextension#LoopDetectedException``."""

    code: str | None = "LoopDetectedException"

    def __init__(
        self,
        data: LoopDetectedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="LoopDetectedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "LoopDetectedException":
        return cls(deserialize_aws_json_1_1(data), message, response=response)
