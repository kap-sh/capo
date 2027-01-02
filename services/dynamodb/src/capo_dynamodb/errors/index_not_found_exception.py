"""Generated from Smithy shape ``com.amazonaws.dynamodb#IndexNotFoundException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_dynamodb.errors import ServiceError

if TYPE_CHECKING:
    import capo_dynamodb.types.error_message


class IndexNotFoundException_(TypedDict, closed=True):
    message: NotRequired["capo_dynamodb.types.error_message.ErrorMessage"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> IndexNotFoundException_:
    out: IndexNotFoundException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class IndexNotFoundException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.dynamodb#IndexNotFoundException``."""

    code: str | None = "IndexNotFoundException"

    def __init__(
        self,
        data: IndexNotFoundException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="IndexNotFoundException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "IndexNotFoundException":
        return cls(_deserialize_aws_json_1_0(data), message, response=response)
