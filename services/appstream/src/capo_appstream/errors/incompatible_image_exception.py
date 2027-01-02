"""Generated from Smithy shape ``com.amazonaws.appstream#IncompatibleImageException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_appstream.errors import ServiceError

if TYPE_CHECKING:
    import capo_appstream.types.error_message


class IncompatibleImageException_(TypedDict, closed=True):
    message: NotRequired["capo_appstream.types.error_message.ErrorMessage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IncompatibleImageException_:
    out: IncompatibleImageException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> IncompatibleImageException_:
    out: IncompatibleImageException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class IncompatibleImageException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appstream#IncompatibleImageException``."""

    code: str | None = "IncompatibleImageException"

    def __init__(
        self,
        data: IncompatibleImageException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="IncompatibleImageException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "IncompatibleImageException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "IncompatibleImageException":
        return cls(_deserialize_cbor(data), message, response=response)
