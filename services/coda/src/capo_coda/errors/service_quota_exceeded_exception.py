"""Generated from Smithy shape ``com.amazonaws.coda#ServiceQuotaExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_coda.errors import ServiceError

if TYPE_CHECKING:
    import capo_coda.types.error_message
    import capo_coda.types.resource_type


class ServiceQuotaExceededException_(TypedDict, closed=True):
    message: "capo_coda.types.error_message.errorMessage"
    """<p>The error description.</p>"""
    quota_code: NotRequired["str"]
    """<p>The Service Quotas quota code of the quota that was exceeded.</p>"""
    service_code: NotRequired["str"]
    """<p>The service code of the quota.</p>"""
    resource_type: NotRequired["capo_coda.types.resource_type.ResourceType"]
    """<p>The type of the resource that the quota limits.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ServiceQuotaExceededException_) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    if "quota_code" in value:
        out["QuotaCode"] = value["quota_code"]
    if "service_code" in value:
        out["ServiceCode"] = value["service_code"]
    if "resource_type" in value:
        import capo_coda.types.resource_type

        out["ResourceType"] = capo_coda.types.resource_type.serialize_aws_json_1_0(
            value["resource_type"]
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ServiceQuotaExceededException_:
    out: ServiceQuotaExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("QuotaCode") is not None:
        out["quota_code"] = data["QuotaCode"]
    if data.get("ServiceCode") is not None:
        out["service_code"] = data["ServiceCode"]
    if data.get("ResourceType") is not None:
        import capo_coda.types.resource_type

        out["resource_type"] = capo_coda.types.resource_type.deserialize_aws_json_1_0(
            data["ResourceType"]
        )
    return out


class ServiceQuotaExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.coda#ServiceQuotaExceededException``."""

    code: str | None = "ServiceQuotaExceededException"

    def __init__(
        self,
        data: ServiceQuotaExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ServiceQuotaExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceQuotaExceededException":
        return cls(deserialize_aws_json_1_0(data), message, response=response)
