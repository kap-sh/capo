"""Generated from Smithy shape ``com.amazonaws.assurance#IntegrityException``."""

import zapros
from typing_extensions import TypedDict

from capo_assurance.errors import ServiceError


class IntegrityException_(TypedDict, closed=True):
    message: "str"


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: IntegrityException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> IntegrityException_:
    out: IntegrityException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class IntegrityException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.assurance#IntegrityException``."""

    code: str | None = "IntegrityException"

    def __init__(
        self,
        data: IntegrityException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="IntegrityException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "IntegrityException":
        return cls(deserialize_cbor(data), message, response=response)
