"""Generated from Smithy shape ``com.amazonaws.connect#InvalidRequestExceptionReason``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.attached_file_invalid_request_exception_reason


class InvalidRequestExceptionReasonAttachedFileInvalidRequestExceptionReasonMember(
    TypedDict, closed=True
):
    AttachedFileInvalidRequestExceptionReason: "capo_connect.types.attached_file_invalid_request_exception_reason.AttachedFileInvalidRequestExceptionReason"


InvalidRequestExceptionReason: TypeAlias = (
    InvalidRequestExceptionReasonAttachedFileInvalidRequestExceptionReasonMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidRequestExceptionReason:
    if data.get("AttachedFileInvalidRequestExceptionReason") is not None:
        import capo_connect.types.attached_file_invalid_request_exception_reason

        return {
            "AttachedFileInvalidRequestExceptionReason": capo_connect.types.attached_file_invalid_request_exception_reason._deserialize_json(
                data["AttachedFileInvalidRequestExceptionReason"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "InvalidRequestExceptionReason: no recognized variant key"
        )
