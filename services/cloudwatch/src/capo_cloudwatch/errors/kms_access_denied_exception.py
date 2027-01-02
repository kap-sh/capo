"""Generated from Smithy shape ``com.amazonaws.cloudwatch#KmsAccessDeniedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element
from capo_cloudwatch.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudwatch.types.string


class KmsAccessDeniedException_(TypedDict, closed=True):
    message: NotRequired["capo_cloudwatch.types.string.String"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> KmsAccessDeniedException_:
    out: KmsAccessDeniedException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> KmsAccessDeniedException_:
    out: KmsAccessDeniedException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> KmsAccessDeniedException_:
    out: KmsAccessDeniedException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class KmsAccessDeniedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudwatch#KmsAccessDeniedException``."""

    code: str | None = "KmsAccessDeniedException"

    def __init__(
        self,
        data: KmsAccessDeniedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="KmsAccessDeniedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "KmsAccessDeniedException":
        return cls(_deserialize_aws_json_1_0(data), message, response=response)

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "KmsAccessDeniedException":
        return cls(_deserialize_query(el), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "KmsAccessDeniedException":
        return cls(_deserialize_cbor(data), message, response=response)
