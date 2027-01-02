"""Generated from Smithy shape ``com.amazonaws.networkfirewall#LogDestinationPermissionException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_network_firewall.errors import ServiceError

if TYPE_CHECKING:
    import capo_network_firewall.types.error_message


class LogDestinationPermissionException_(TypedDict, closed=True):
    message: NotRequired["capo_network_firewall.types.error_message.ErrorMessage"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> LogDestinationPermissionException_:
    out: LogDestinationPermissionException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LogDestinationPermissionException_:
    out: LogDestinationPermissionException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class LogDestinationPermissionException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.networkfirewall#LogDestinationPermissionException``."""

    code: str | None = "LogDestinationPermissionException"

    def __init__(
        self,
        data: LogDestinationPermissionException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="LogDestinationPermissionException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "LogDestinationPermissionException":
        return cls(_deserialize_aws_json_1_0(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "LogDestinationPermissionException":
        return cls(_deserialize_cbor(data), message, response=response)
