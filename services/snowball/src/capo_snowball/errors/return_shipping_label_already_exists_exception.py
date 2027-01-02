"""Generated from Smithy shape ``com.amazonaws.snowball#ReturnShippingLabelAlreadyExistsException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_snowball.errors import ServiceError

if TYPE_CHECKING:
    import capo_snowball.types.string


class ReturnShippingLabelAlreadyExistsException_(TypedDict, closed=True):
    message: NotRequired["capo_snowball.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReturnShippingLabelAlreadyExistsException_:
    out: ReturnShippingLabelAlreadyExistsException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ReturnShippingLabelAlreadyExistsException_:
    out: ReturnShippingLabelAlreadyExistsException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class ReturnShippingLabelAlreadyExistsException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.snowball#ReturnShippingLabelAlreadyExistsException``."""

    code: str | None = "ReturnShippingLabelAlreadyExistsException"

    def __init__(
        self,
        data: ReturnShippingLabelAlreadyExistsException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ReturnShippingLabelAlreadyExistsException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ReturnShippingLabelAlreadyExistsException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ReturnShippingLabelAlreadyExistsException":
        return cls(_deserialize_cbor(data), message, response=response)
