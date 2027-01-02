"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cost_optimization_hub.errors import ServiceError

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.validation_exception_details
    import capo_cost_optimization_hub.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: "str"
    reason: NotRequired[
        "capo_cost_optimization_hub.types.validation_exception_reason.ValidationExceptionReason"
    ]
    """<p>The reason for the validation exception.</p>"""
    fields: NotRequired[
        "capo_cost_optimization_hub.types.validation_exception_details.ValidationExceptionDetails"
    ]
    """<p>The list of fields that are invalid.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_cost_optimization_hub.types.validation_exception_reason

        out["reason"] = (
            capo_cost_optimization_hub.types.validation_exception_reason._deserialize_aws_json_1_0(
                data["reason"]
            )
        )
    if data.get("fields") is not None:
        import capo_cost_optimization_hub.types.validation_exception_details

        out["fields"] = (
            capo_cost_optimization_hub.types.validation_exception_details._deserialize_aws_json_1_0(
                data["fields"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.costoptimizationhub#ValidationException``."""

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
    def _from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(_deserialize_aws_json_1_0(data), message, response=response)
