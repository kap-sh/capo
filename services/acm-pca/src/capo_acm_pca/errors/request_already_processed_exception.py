"""Generated from Smithy shape ``com.amazonaws.acmpca#RequestAlreadyProcessedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_acm_pca.errors import ServiceError

if TYPE_CHECKING:
    import capo_acm_pca.types.string


class RequestAlreadyProcessedException_(TypedDict, closed=True):
    message: NotRequired["capo_acm_pca.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RequestAlreadyProcessedException_:
    out: RequestAlreadyProcessedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RequestAlreadyProcessedException_:
    out: RequestAlreadyProcessedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class RequestAlreadyProcessedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.acmpca#RequestAlreadyProcessedException``."""

    code: str | None = "RequestAlreadyProcessedException"

    def __init__(
        self,
        data: RequestAlreadyProcessedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="RequestAlreadyProcessedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "RequestAlreadyProcessedException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "RequestAlreadyProcessedException":
        return cls(_deserialize_cbor(data), message, response=response)
