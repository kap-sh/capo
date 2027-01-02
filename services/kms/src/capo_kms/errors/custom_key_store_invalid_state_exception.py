"""Generated from Smithy shape ``com.amazonaws.kms#CustomKeyStoreInvalidStateException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_kms.errors import ServiceError

if TYPE_CHECKING:
    import capo_kms.types.error_message_type


class CustomKeyStoreInvalidStateException_(TypedDict, closed=True):
    message: NotRequired["capo_kms.types.error_message_type.ErrorMessageType"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CustomKeyStoreInvalidStateException_:
    out: CustomKeyStoreInvalidStateException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class CustomKeyStoreInvalidStateException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.kms#CustomKeyStoreInvalidStateException``."""

    code: str | None = "CustomKeyStoreInvalidStateException"

    def __init__(
        self,
        data: CustomKeyStoreInvalidStateException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="CustomKeyStoreInvalidStateException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "CustomKeyStoreInvalidStateException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
