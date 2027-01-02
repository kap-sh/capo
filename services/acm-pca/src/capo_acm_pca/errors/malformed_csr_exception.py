"""Generated from Smithy shape ``com.amazonaws.acmpca#MalformedCSRException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_acm_pca.errors import ServiceError

if TYPE_CHECKING:
    import capo_acm_pca.types.string


class MalformedCSRException_(TypedDict, closed=True):
    message: NotRequired["capo_acm_pca.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MalformedCSRException_:
    out: MalformedCSRException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> MalformedCSRException_:
    out: MalformedCSRException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class MalformedCSRException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.acmpca#MalformedCSRException``."""

    code: str | None = "MalformedCSRException"

    def __init__(
        self,
        data: MalformedCSRException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="MalformedCSRException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "MalformedCSRException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "MalformedCSRException":
        return cls(_deserialize_cbor(data), message, response=response)
