"""Generated from Smithy shape ``com.amazonaws.context#ThrottlingException``."""

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_context.errors import ServiceError


class ThrottlingException_(TypedDict, closed=True):
    message: "str"
    """<p>A message that describes the error.</p>"""
    service_code: NotRequired["str"]
    """<p>The code of the service whose quota throttled the request.</p>"""
    quota_code: NotRequired["str"]
    """<p>The code of the quota that throttled the request.</p>"""
    retry_after_seconds: NotRequired["int"]
    """<p>The number of seconds to wait before you retry the request, if AWS Context provides one.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ThrottlingException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "service_code" in value:
        out["serviceCode"] = value["service_code"]
    if "quota_code" in value:
        out["quotaCode"] = value["quota_code"]
    if "retry_after_seconds" in value:
        out["retryAfterSeconds"] = value["retry_after_seconds"]
    return out


def deserialize_cbor(data: dict) -> ThrottlingException_:
    out: ThrottlingException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("serviceCode") is not None:
        out["service_code"] = data["serviceCode"]
    if data.get("quotaCode") is not None:
        out["quota_code"] = data["quotaCode"]
    if data.get("retryAfterSeconds") is not None:
        out["retry_after_seconds"] = data["retryAfterSeconds"]
    return out


class ThrottlingException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.context#ThrottlingException``."""

    code: str | None = "ThrottlingException"

    def __init__(
        self,
        data: ThrottlingException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=True,
            is_retryable=True,
            code="ThrottlingException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ThrottlingException":
        return cls(deserialize_cbor(data), message, response=response)
