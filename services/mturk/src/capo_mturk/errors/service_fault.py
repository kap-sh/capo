"""Generated from Smithy shape ``com.amazonaws.mturk#ServiceFault``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_mturk.errors import ServiceError

if TYPE_CHECKING:
    import capo_mturk.types.exception_message
    import capo_mturk.types.turk_error_code


class ServiceFault_(TypedDict, closed=True):
    message: NotRequired["capo_mturk.types.exception_message.ExceptionMessage"]
    turk_error_code: NotRequired["capo_mturk.types.turk_error_code.TurkErrorCode"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServiceFault_:
    out: ServiceFault_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("TurkErrorCode") is not None:
        out["turk_error_code"] = data["TurkErrorCode"]
    return out


class ServiceFault(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.mturk#ServiceFault``."""

    code: str | None = "ServiceFault"

    def __init__(
        self,
        data: ServiceFault_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="ServiceFault",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceFault":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
