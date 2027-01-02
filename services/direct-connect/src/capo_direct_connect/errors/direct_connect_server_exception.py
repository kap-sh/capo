"""Generated from Smithy shape ``com.amazonaws.directconnect#DirectConnectServerException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_direct_connect.errors import ServiceError

if TYPE_CHECKING:
    import capo_direct_connect.types.error_message


class DirectConnectServerException_(TypedDict, closed=True):
    message: NotRequired["capo_direct_connect.types.error_message.ErrorMessage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DirectConnectServerException_:
    out: DirectConnectServerException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DirectConnectServerException_:
    out: DirectConnectServerException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class DirectConnectServerException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.directconnect#DirectConnectServerException``."""

    code: str | None = "DirectConnectServerException"

    def __init__(
        self,
        data: DirectConnectServerException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="DirectConnectServerException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DirectConnectServerException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DirectConnectServerException":
        return cls(_deserialize_cbor(data), message, response=response)
