"""Generated from Smithy shape ``com.amazonaws.ssm#IncompatiblePolicyException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_ssm.errors import ServiceError

if TYPE_CHECKING:
    import capo_ssm.types.string


class IncompatiblePolicyException_(TypedDict, closed=True):
    message: NotRequired["capo_ssm.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IncompatiblePolicyException_:
    out: IncompatiblePolicyException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class IncompatiblePolicyException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.ssm#IncompatiblePolicyException``."""

    code: str | None = "IncompatiblePolicyException"

    def __init__(
        self,
        data: IncompatiblePolicyException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="IncompatiblePolicyException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "IncompatiblePolicyException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
