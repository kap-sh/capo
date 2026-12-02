"""Generated from Smithy shape ``com.amazonaws.elbproxy#OperationNotPermittedException``."""

import zapros
from typing_extensions import TypedDict

from capo_elb_proxy.errors import ServiceError


class OperationNotPermittedException_(TypedDict, closed=True):
    message: "str"
    """Description of the error"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OperationNotPermittedException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> OperationNotPermittedException_:
    out: OperationNotPermittedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class OperationNotPermittedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.elbproxy#OperationNotPermittedException``."""

    code: str | None = "OperationNotPermittedException"

    def __init__(
        self,
        data: OperationNotPermittedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="OperationNotPermittedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "OperationNotPermittedException":
        return cls(deserialize_cbor(data), message, response=response)
