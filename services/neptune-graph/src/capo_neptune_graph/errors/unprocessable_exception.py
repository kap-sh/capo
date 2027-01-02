"""Generated from Smithy shape ``com.amazonaws.neptunegraph#UnprocessableException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_neptune_graph.errors import ServiceError

if TYPE_CHECKING:
    import capo_neptune_graph.types.unprocessable_exception_reason


class UnprocessableException_(TypedDict, closed=True):
    message: "str"
    """<p>A message describing the problem.</p>"""
    reason: "capo_neptune_graph.types.unprocessable_exception_reason.UnprocessableExceptionReason"
    """<p>The reason for the unprocessable exception.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnprocessableException_:
    out: UnprocessableException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_neptune_graph.types.unprocessable_exception_reason

        out["reason"] = (
            capo_neptune_graph.types.unprocessable_exception_reason._deserialize_json(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_neptune_graph.types.unprocessable_exception_reason.UnprocessableExceptionReason",
            "",
        )
    return out


class UnprocessableException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.neptunegraph#UnprocessableException``."""

    code: str | None = "UnprocessableException"

    def __init__(
        self,
        data: UnprocessableException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="UnprocessableException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "UnprocessableException":
        return cls(_deserialize_json(data), message, response=response)
