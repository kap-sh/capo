"""Generated from Smithy shape ``com.amazonaws.storagegateway#ServiceUnavailableError``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_storage_gateway.errors import ServiceError

if TYPE_CHECKING:
    import capo_storage_gateway.types.storage_gateway_error
    import capo_storage_gateway.types.string


class ServiceUnavailableError_(TypedDict, closed=True):
    message: NotRequired["capo_storage_gateway.types.string.string"]
    """<p>A human-readable message describing the error that occurred.</p>"""
    error: NotRequired[
        "capo_storage_gateway.types.storage_gateway_error.StorageGatewayError"
    ]
    """<p>A <a>StorageGatewayError</a> that provides more information about the cause of the error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServiceUnavailableError_:
    out: ServiceUnavailableError_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("error") is not None:
        import capo_storage_gateway.types.storage_gateway_error

        out["error"] = (
            capo_storage_gateway.types.storage_gateway_error._deserialize_aws_json_1_1(
                data["error"]
            )
        )
    return out


class ServiceUnavailableError(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.storagegateway#ServiceUnavailableError``."""

    code: str | None = "ServiceUnavailableError"

    def __init__(
        self,
        data: ServiceUnavailableError_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="ServiceUnavailableError",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceUnavailableError":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
