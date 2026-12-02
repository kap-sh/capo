"""Generated from Smithy shape ``com.amazonaws.backupexternal#ServiceQuotaExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_backup_external.errors import ServiceError

if TYPE_CHECKING:
    import capo_backup_external.types.service_quota_resource_type


class ServiceQuotaExceededException_(TypedDict, closed=True):
    message: "str"
    resource_type: NotRequired[
        "capo_backup_external.types.service_quota_resource_type.ServiceQuotaResourceType"
    ]
    """Type of the resource that ResourceId identifies."""
    resource_id: NotRequired["str"]
    """Identifier of the resource the quota is counted within. For a per-account quota, the account ID."""
    service_code: NotRequired["str"]
    """Service code of the originating service."""


# --- restJson1 ser/de ---
def serialize_json(value: ServiceQuotaExceededException_) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    if "resource_type" in value:
        import capo_backup_external.types.service_quota_resource_type

        out["ResourceType"] = (
            capo_backup_external.types.service_quota_resource_type.serialize_json(
                value["resource_type"]
            )
        )
    if "resource_id" in value:
        out["ResourceId"] = value["resource_id"]
    if "service_code" in value:
        out["ServiceCode"] = value["service_code"]
    return out


def deserialize_json(data: dict) -> ServiceQuotaExceededException_:
    out: ServiceQuotaExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("ResourceType") is not None:
        import capo_backup_external.types.service_quota_resource_type

        out["resource_type"] = (
            capo_backup_external.types.service_quota_resource_type.deserialize_json(
                data["ResourceType"]
            )
        )
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ServiceCode") is not None:
        out["service_code"] = data["ServiceCode"]
    return out


class ServiceQuotaExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.backupexternal#ServiceQuotaExceededException``."""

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
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceQuotaExceededException":
        return cls(deserialize_json(data), message, response=response)
