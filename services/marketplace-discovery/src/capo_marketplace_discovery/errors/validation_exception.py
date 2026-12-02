"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_marketplace_discovery.errors import ServiceError

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.exception_message
    import capo_marketplace_discovery.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_marketplace_discovery.types.exception_message.ExceptionMessage"
    ]
    reason: NotRequired[
        "capo_marketplace_discovery.types.validation_exception_reason.ValidationExceptionReason"
    ]
    """<p>The reason that the input fails to satisfy the constraints that the Discovery API specifies. This field has one of the following values:</p> <dl> <dt>INVALID_PAGINATION_TOKEN</dt> <dd> <p>The <code>nextToken</code> value is malformed, expired, or belongs to a different request. Start the pagination again from the first page.</p> </dd> <dt>MALFORMED_REQUEST_PARAMETERS</dt> <dd> <p>One or more request parameters have an invalid value. Correct the parameters that you specified, and then resubmit your request.</p> </dd> <dt>PAGINATION_LIMIT_EXCEEDED</dt> <dd> <p>The request asks for results beyond the deepest page that the operation returns. Narrow your request with filters or a more specific search.</p> </dd> </dl>"""


# --- restJson1 ser/de ---
def serialize_json(value: ValidationException_) -> dict:
    out: dict = {}
    if "message" in value:
        out["message"] = value["message"]
    if "reason" in value:
        import capo_marketplace_discovery.types.validation_exception_reason

        out["reason"] = (
            capo_marketplace_discovery.types.validation_exception_reason.serialize_json(
                value["reason"]
            )
        )
    return out


def deserialize_json(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("reason") is not None:
        import capo_marketplace_discovery.types.validation_exception_reason

        out["reason"] = (
            capo_marketplace_discovery.types.validation_exception_reason.deserialize_json(
                data["reason"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.marketplacediscovery#ValidationException``."""

    code: str | None = "ValidationException"

    def __init__(
        self,
        data: ValidationException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ValidationException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(deserialize_json(data), message, response=response)
