"""Generated from Smithy shape ``com.amazonaws.organizations#HandshakeConstraintViolationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_organizations.errors import ServiceError

if TYPE_CHECKING:
    import capo_organizations.types.exception_message
    import capo_organizations.types.handshake_constraint_violation_exception_reason


class HandshakeConstraintViolationException_(TypedDict, closed=True):
    message: NotRequired["capo_organizations.types.exception_message.ExceptionMessage"]
    reason: NotRequired[
        "capo_organizations.types.handshake_constraint_violation_exception_reason.HandshakeConstraintViolationExceptionReason"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HandshakeConstraintViolationException_:
    out: HandshakeConstraintViolationException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Reason") is not None:
        import capo_organizations.types.handshake_constraint_violation_exception_reason

        out["reason"] = (
            capo_organizations.types.handshake_constraint_violation_exception_reason._deserialize_aws_json_1_1(
                data["Reason"]
            )
        )
    return out


class HandshakeConstraintViolationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.organizations#HandshakeConstraintViolationException``."""

    code: str | None = "HandshakeConstraintViolationException"

    def __init__(
        self,
        data: HandshakeConstraintViolationException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="HandshakeConstraintViolationException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "HandshakeConstraintViolationException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
