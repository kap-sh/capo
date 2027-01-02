"""Generated from Smithy shape ``com.amazonaws.kms#XksProxyVpcEndpointServiceInUseException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_kms.errors import ServiceError

if TYPE_CHECKING:
    import capo_kms.types.error_message_type


class XksProxyVpcEndpointServiceInUseException_(TypedDict, closed=True):
    message: NotRequired["capo_kms.types.error_message_type.ErrorMessageType"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> XksProxyVpcEndpointServiceInUseException_:
    out: XksProxyVpcEndpointServiceInUseException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class XksProxyVpcEndpointServiceInUseException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.kms#XksProxyVpcEndpointServiceInUseException``."""

    code: str | None = "XksProxyVpcEndpointServiceInUseException"

    def __init__(
        self,
        data: XksProxyVpcEndpointServiceInUseException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="XksProxyVpcEndpointServiceInUseException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "XksProxyVpcEndpointServiceInUseException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
