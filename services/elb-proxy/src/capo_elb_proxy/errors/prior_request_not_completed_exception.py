"""Generated from Smithy shape ``com.amazonaws.elbproxy#PriorRequestNotCompletedException``."""

import zapros
from typing_extensions import TypedDict

from capo_elb_proxy.errors import ServiceError


class PriorRequestNotCompletedException_(TypedDict, closed=True):
    message: "str"
    """Description of the error"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PriorRequestNotCompletedException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> PriorRequestNotCompletedException_:
    out: PriorRequestNotCompletedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class PriorRequestNotCompletedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.elbproxy#PriorRequestNotCompletedException``."""

    code: str | None = "PriorRequestNotCompletedException"

    def __init__(
        self,
        data: PriorRequestNotCompletedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="PriorRequestNotCompletedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "PriorRequestNotCompletedException":
        return cls(deserialize_cbor(data), message, response=response)
