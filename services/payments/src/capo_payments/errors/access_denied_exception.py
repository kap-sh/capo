"""Generated from Smithy shape ``com.amazonaws.payments#AccessDeniedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_payments.errors import ServiceError

if TYPE_CHECKING:
    import capo_payments.types.access_denied_exception_reason


class AccessDeniedException_(TypedDict, closed=True):
    message: "str"
    reason: NotRequired[
        "capo_payments.types.access_denied_exception_reason.AccessDeniedExceptionReason"
    ]
    """<p>The reason that access was denied. The following values are valid:</p> <ul> <li> <p> <code>NOT_AUTHORIZED</code> – Your IAM policies don't allow this action.</p> </li> <li> <p> <code>INVALID_ACCOUNT_STATE</code> – Your Amazon Web Services account isn't in a state that allows this action, for example because registration isn't complete or the account is suspended.</p> </li> <li> <p> <code>OTHER</code> – Access was denied for another reason.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AccessDeniedException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "reason" in value:
        import capo_payments.types.access_denied_exception_reason

        out["reason"] = (
            capo_payments.types.access_denied_exception_reason.serialize_aws_json_1_0(
                value["reason"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> AccessDeniedException_:
    out: AccessDeniedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_payments.types.access_denied_exception_reason

        out["reason"] = (
            capo_payments.types.access_denied_exception_reason.deserialize_aws_json_1_0(
                data["reason"]
            )
        )
    return out


class AccessDeniedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.payments#AccessDeniedException``."""

    code: str | None = "AccessDeniedException"

    def __init__(
        self,
        data: AccessDeniedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="AccessDeniedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "AccessDeniedException":
        return cls(deserialize_aws_json_1_0(data), message, response=response)
