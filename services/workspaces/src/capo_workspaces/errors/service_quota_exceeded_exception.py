"""Generated from Smithy shape ``com.amazonaws.workspaces#ServiceQuotaExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_workspaces.errors import ServiceError

if TYPE_CHECKING:
    import capo_workspaces.types.exception_message
    import capo_workspaces.types.exception_quota_code
    import capo_workspaces.types.exception_resource_id
    import capo_workspaces.types.exception_resource_type
    import capo_workspaces.types.exception_service_code


class ServiceQuotaExceededException_(TypedDict, closed=True):
    message: "capo_workspaces.types.exception_message.ExceptionMessage"
    """<p>The exception error message.</p>"""
    resource_id: NotRequired[
        "capo_workspaces.types.exception_resource_id.ExceptionResourceId"
    ]
    """<p>The identifier of the resource whose quota would be exceeded. This field is present only when known.</p>"""
    resource_type: NotRequired[
        "capo_workspaces.types.exception_resource_type.ExceptionResourceType"
    ]
    """<p>The type of the resource whose quota would be exceeded. This field is present only when known.</p>"""
    service_code: NotRequired[
        "capo_workspaces.types.exception_service_code.ExceptionServiceCode"
    ]
    """<p>The code of the service that owns the quota. This field is present only when known.</p>"""
    quota_code: NotRequired[
        "capo_workspaces.types.exception_quota_code.ExceptionQuotaCode"
    ]
    """<p>The code of the quota that would be exceeded. This field is present only when known.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ServiceQuotaExceededException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "resource_id" in value:
        out["ResourceId"] = value["resource_id"]
    if "resource_type" in value:
        out["ResourceType"] = value["resource_type"]
    if "service_code" in value:
        out["ServiceCode"] = value["service_code"]
    if "quota_code" in value:
        out["QuotaCode"] = value["quota_code"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ServiceQuotaExceededException_:
    out: ServiceQuotaExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("ServiceCode") is not None:
        out["service_code"] = data["ServiceCode"]
    if data.get("QuotaCode") is not None:
        out["quota_code"] = data["QuotaCode"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ServiceQuotaExceededException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "resource_id" in value:
        out["ResourceId"] = value["resource_id"]
    if "resource_type" in value:
        out["ResourceType"] = value["resource_type"]
    if "service_code" in value:
        out["ServiceCode"] = value["service_code"]
    if "quota_code" in value:
        out["QuotaCode"] = value["quota_code"]
    return out


def deserialize_cbor(data: dict) -> ServiceQuotaExceededException_:
    out: ServiceQuotaExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("ServiceCode") is not None:
        out["service_code"] = data["ServiceCode"]
    if data.get("QuotaCode") is not None:
        out["quota_code"] = data["QuotaCode"]
    return out


class ServiceQuotaExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.workspaces#ServiceQuotaExceededException``."""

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
    def from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceQuotaExceededException":
        return cls(deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceQuotaExceededException":
        return cls(deserialize_cbor(data), message, response=response)
