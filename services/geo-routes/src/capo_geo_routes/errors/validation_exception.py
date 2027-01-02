"""Generated from Smithy shape ``com.amazonaws.georoutes#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_geo_routes.errors import ServiceError

if TYPE_CHECKING:
    import capo_geo_routes.types.validation_exception_field_list
    import capo_geo_routes.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: "str"
    reason: (
        "capo_geo_routes.types.validation_exception_reason.ValidationExceptionReason"
    )
    """<p>A message with the reason for the validation exception error.</p>"""
    field_list: "capo_geo_routes.types.validation_exception_field_list.ValidationExceptionFieldList"
    """<p>The field where the invalid entry was detected.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_geo_routes.types.validation_exception_reason

        out["reason"] = (
            capo_geo_routes.types.validation_exception_reason._deserialize_json(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_geo_routes.types.validation_exception_reason.ValidationExceptionReason",
            "",
        )
    if data.get("fieldList") is not None:
        import capo_geo_routes.types.validation_exception_field_list

        out["field_list"] = (
            capo_geo_routes.types.validation_exception_field_list._deserialize_json(
                data["fieldList"]
            )
        )
    else:
        out["field_list"] = []
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.georoutes#ValidationException``."""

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
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(_deserialize_json(data), message, response=response)
