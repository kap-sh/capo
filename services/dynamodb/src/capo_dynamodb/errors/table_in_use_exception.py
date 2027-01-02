"""Generated from Smithy shape ``com.amazonaws.dynamodb#TableInUseException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_dynamodb.errors import ServiceError

if TYPE_CHECKING:
    import capo_dynamodb.types.error_message


class TableInUseException_(TypedDict, closed=True):
    message: NotRequired["capo_dynamodb.types.error_message.ErrorMessage"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> TableInUseException_:
    out: TableInUseException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class TableInUseException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.dynamodb#TableInUseException``."""

    code: str | None = "TableInUseException"

    def __init__(
        self,
        data: TableInUseException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="TableInUseException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "TableInUseException":
        return cls(_deserialize_aws_json_1_0(data), message, response=response)
