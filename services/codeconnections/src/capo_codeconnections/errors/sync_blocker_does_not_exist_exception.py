"""Generated from Smithy shape ``com.amazonaws.codeconnections#SyncBlockerDoesNotExistException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_codeconnections.errors import ServiceError

if TYPE_CHECKING:
    import capo_codeconnections.types.error_message


class SyncBlockerDoesNotExistException_(TypedDict, closed=True):
    message: NotRequired["capo_codeconnections.types.error_message.ErrorMessage"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SyncBlockerDoesNotExistException_:
    out: SyncBlockerDoesNotExistException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SyncBlockerDoesNotExistException_:
    out: SyncBlockerDoesNotExistException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class SyncBlockerDoesNotExistException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.codeconnections#SyncBlockerDoesNotExistException``."""

    code: str | None = "SyncBlockerDoesNotExistException"

    def __init__(
        self,
        data: SyncBlockerDoesNotExistException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="SyncBlockerDoesNotExistException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "SyncBlockerDoesNotExistException":
        return cls(_deserialize_aws_json_1_0(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "SyncBlockerDoesNotExistException":
        return cls(_deserialize_cbor(data), message, response=response)
