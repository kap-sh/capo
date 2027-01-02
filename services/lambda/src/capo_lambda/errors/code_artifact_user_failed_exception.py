"""Generated from Smithy shape ``com.amazonaws.lambda#CodeArtifactUserFailedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_lambda.errors import ServiceError

if TYPE_CHECKING:
    import capo_lambda.types.string


class CodeArtifactUserFailedException_(TypedDict, closed=True):
    type: NotRequired["capo_lambda.types.string.String"]
    """<p>The exception type.</p>"""
    message: NotRequired["capo_lambda.types.string.String"]
    """<p>The exception message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeArtifactUserFailedException_:
    out: CodeArtifactUserFailedException_ = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class CodeArtifactUserFailedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lambda#CodeArtifactUserFailedException``."""

    code: str | None = "CodeArtifactUserFailedException"

    def __init__(
        self,
        data: CodeArtifactUserFailedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="CodeArtifactUserFailedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "CodeArtifactUserFailedException":
        return cls(_deserialize_json(data), message, response=response)
