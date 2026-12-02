"""Generated from Smithy shape ``com.amazonaws.sts#InvalidSubjectCredentialsException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element
from capo_sts.errors import ServiceError

if TYPE_CHECKING:
    import capo_sts.types.invalid_subject_credentials_message


class InvalidSubjectCredentialsException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_sts.types.invalid_subject_credentials_message.InvalidSubjectCredentialsMessage"
    ]


# --- awsQuery ser/de ---
def serialize_query(
    value: InvalidSubjectCredentialsException_,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "message" in value:
        pairs.append((f"{key_prefix}message", str(value["message"])))


def deserialize_query(el: Element) -> InvalidSubjectCredentialsException_:
    out: InvalidSubjectCredentialsException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class InvalidSubjectCredentialsException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sts#InvalidSubjectCredentialsException``."""

    code: str | None = "InvalidSubjectCredentialsException"

    def __init__(
        self,
        data: InvalidSubjectCredentialsException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidSubjectCredentialsException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidSubjectCredentialsException":
        return cls(deserialize_query(el), message, response=response)
