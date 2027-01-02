"""Generated from Smithy shape ``com.amazonaws.memorydb#InsufficientClusterCapacityFault``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_memorydb.errors import ServiceError

if TYPE_CHECKING:
    import capo_memorydb.types.exception_message


class InsufficientClusterCapacityFault_(TypedDict, closed=True):
    message: NotRequired["capo_memorydb.types.exception_message.ExceptionMessage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InsufficientClusterCapacityFault_:
    out: InsufficientClusterCapacityFault_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> InsufficientClusterCapacityFault_:
    out: InsufficientClusterCapacityFault_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InsufficientClusterCapacityFault(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.memorydb#InsufficientClusterCapacityFault``."""

    code: str | None = "InsufficientClusterCapacityFault"

    def __init__(
        self,
        data: InsufficientClusterCapacityFault_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InsufficientClusterCapacityFault",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InsufficientClusterCapacityFault":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InsufficientClusterCapacityFault":
        return cls(_deserialize_cbor(data), message, response=response)
