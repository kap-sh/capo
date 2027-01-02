"""Generated from Smithy shape ``com.amazonaws.ssm#InvalidFilterKey``."""

import zapros
from typing_extensions import TypedDict

from capo_ssm.errors import ServiceError


class InvalidFilterKey_(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InvalidFilterKey_:
    out: InvalidFilterKey_ = {}  # type: ignore[typeddict-item]
    return out


class InvalidFilterKey(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.ssm#InvalidFilterKey``."""

    code: str | None = "InvalidFilterKey"

    def __init__(
        self,
        data: InvalidFilterKey_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidFilterKey",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidFilterKey":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
