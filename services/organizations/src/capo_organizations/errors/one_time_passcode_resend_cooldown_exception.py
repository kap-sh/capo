"""Generated from Smithy shape ``com.amazonaws.organizations#OneTimePasscodeResendCooldownException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_organizations.errors import ServiceError

if TYPE_CHECKING:
    import capo_organizations.types.exception_message
    import capo_organizations.types.timestamp


class OneTimePasscodeResendCooldownException_(TypedDict, closed=True):
    message: NotRequired["capo_organizations.types.exception_message.ExceptionMessage"]
    next_passcode_available_at: NotRequired[
        "capo_organizations.types.timestamp.Timestamp"
    ]
    """<p>The date and time when you can request the next one-time passcode.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: OneTimePasscodeResendCooldownException_) -> dict:
    out: dict = {}
    if "message" in value:
        out["Message"] = value["message"]
    if "next_passcode_available_at" in value:
        import capo_organizations.types.timestamp

        out["NextPasscodeAvailableAt"] = (
            capo_organizations.types.timestamp.serialize_aws_json_1_1(
                value["next_passcode_available_at"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> OneTimePasscodeResendCooldownException_:
    out: OneTimePasscodeResendCooldownException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("NextPasscodeAvailableAt") is not None:
        import capo_organizations.types.timestamp

        out["next_passcode_available_at"] = (
            capo_organizations.types.timestamp.deserialize_aws_json_1_1(
                data["NextPasscodeAvailableAt"]
            )
        )
    return out


class OneTimePasscodeResendCooldownException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.organizations#OneTimePasscodeResendCooldownException``."""

    code: str | None = "OneTimePasscodeResendCooldownException"

    def __init__(
        self,
        data: OneTimePasscodeResendCooldownException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="OneTimePasscodeResendCooldownException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "OneTimePasscodeResendCooldownException":
        return cls(deserialize_aws_json_1_1(data), message, response=response)
