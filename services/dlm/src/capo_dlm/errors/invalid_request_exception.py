"""Generated from Smithy shape ``com.amazonaws.dlm#InvalidRequestException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_dlm.errors import ServiceError

if TYPE_CHECKING:
    import capo_dlm.types.error_code
    import capo_dlm.types.error_message
    import capo_dlm.types.parameter_list


class InvalidRequestException_(TypedDict, closed=True):
    message: NotRequired["capo_dlm.types.error_message.ErrorMessage"]
    code: NotRequired["capo_dlm.types.error_code.ErrorCode"]
    required_parameters: NotRequired["capo_dlm.types.parameter_list.ParameterList"]
    """<p>The request omitted one or more required parameters.</p>"""
    mutually_exclusive_parameters: NotRequired[
        "capo_dlm.types.parameter_list.ParameterList"
    ]
    """<p>The request included parameters that cannot be provided together.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidRequestException_:
    out: InvalidRequestException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("RequiredParameters") is not None:
        import capo_dlm.types.parameter_list

        out["required_parameters"] = capo_dlm.types.parameter_list._deserialize_json(
            data["RequiredParameters"]
        )
    if data.get("MutuallyExclusiveParameters") is not None:
        import capo_dlm.types.parameter_list

        out["mutually_exclusive_parameters"] = (
            capo_dlm.types.parameter_list._deserialize_json(
                data["MutuallyExclusiveParameters"]
            )
        )
    return out


class InvalidRequestException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.dlm#InvalidRequestException``."""

    code: str | None = "InvalidRequestException"

    def __init__(
        self,
        data: InvalidRequestException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidRequestException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidRequestException":
        return cls(_deserialize_json(data), message, response=response)
