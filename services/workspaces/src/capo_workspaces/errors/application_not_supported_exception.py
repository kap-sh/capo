"""Generated from Smithy shape ``com.amazonaws.workspaces#ApplicationNotSupportedException``."""

import zapros
from typing_extensions import TypedDict

from capo_workspaces.errors import ServiceError


class ApplicationNotSupportedException_(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ApplicationNotSupportedException_:
    out: ApplicationNotSupportedException_ = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ApplicationNotSupportedException_:
    out: ApplicationNotSupportedException_ = {}  # type: ignore[typeddict-item]
    return out


class ApplicationNotSupportedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.workspaces#ApplicationNotSupportedException``."""

    code: str | None = "ApplicationNotSupportedException"

    def __init__(
        self,
        data: ApplicationNotSupportedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ApplicationNotSupportedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ApplicationNotSupportedException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ApplicationNotSupportedException":
        return cls(_deserialize_cbor(data), message, response=response)
