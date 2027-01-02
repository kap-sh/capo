"""Generated from Smithy shape ``com.amazonaws.connect#ServiceQuotaExceededExceptionReason``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.attached_file_service_quota_exceeded_exception_reason


class ServiceQuotaExceededExceptionReasonAttachedFileServiceQuotaExceededExceptionReasonMember(
    TypedDict, closed=True
):
    AttachedFileServiceQuotaExceededExceptionReason: "capo_connect.types.attached_file_service_quota_exceeded_exception_reason.AttachedFileServiceQuotaExceededExceptionReason"


ServiceQuotaExceededExceptionReason: TypeAlias = (
    ServiceQuotaExceededExceptionReasonAttachedFileServiceQuotaExceededExceptionReasonMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceQuotaExceededExceptionReason:
    if data.get("AttachedFileServiceQuotaExceededExceptionReason") is not None:
        import capo_connect.types.attached_file_service_quota_exceeded_exception_reason

        return {
            "AttachedFileServiceQuotaExceededExceptionReason": capo_connect.types.attached_file_service_quota_exceeded_exception_reason._deserialize_json(
                data["AttachedFileServiceQuotaExceededExceptionReason"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ServiceQuotaExceededExceptionReason: no recognized variant key"
        )
