"""Generated from Smithy shape ``com.amazonaws.transcribe#BadRequestException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_transcribe.errors import ServiceError

if TYPE_CHECKING:
    import capo_transcribe.types.bad_request_exception_reason
    import capo_transcribe.types.failure_reason


class BadRequestException_(TypedDict, closed=True):
    message: NotRequired["capo_transcribe.types.failure_reason.FailureReason"]
    reason: NotRequired[
        "capo_transcribe.types.bad_request_exception_reason.BadRequestExceptionReason"
    ]
    """<p>A code that identifies why the audio in your request was rejected. Currently, <code>TranscribeAudio</code> returns this field, and only for problems with your audio. It isn't returned for other validation errors.</p> <p>Possible values:</p> <ul> <li> <p> <code>audioTooLong</code>: The audio is longer than the maximum duration of 1 hour.</p> </li> <li> <p> <code>audioTooShort</code>: The audio is shorter than 0.5 seconds.</p> </li> <li> <p> <code>audioFileTooLarge</code>: The audio is larger than the maximum size.</p> </li> <li> <p> <code>unsupportedAudioFormat</code>: The media format isn't supported.</p> </li> <li> <p> <code>unsupportedChannelCount</code>: You enabled <code>ChannelIdentification</code> and the audio has more than two channels.</p> </li> <li> <p> <code>invalidAudio</code>: Amazon Transcribe couldn't decode the audio.</p> </li> <li> <p> <code>mediaDownloadFailed</code>: Amazon Transcribe couldn't download the audio at your <code>MediaFileUri</code>.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BadRequestException_) -> dict:
    out: dict = {}
    if "message" in value:
        out["Message"] = value["message"]
    if "reason" in value:
        import capo_transcribe.types.bad_request_exception_reason

        out["Reason"] = (
            capo_transcribe.types.bad_request_exception_reason.serialize_aws_json_1_1(
                value["reason"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> BadRequestException_:
    out: BadRequestException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Reason") is not None:
        import capo_transcribe.types.bad_request_exception_reason

        out["reason"] = (
            capo_transcribe.types.bad_request_exception_reason.deserialize_aws_json_1_1(
                data["Reason"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BadRequestException_) -> dict:
    out: dict = {}
    if "message" in value:
        out["Message"] = value["message"]
    if "reason" in value:
        import capo_transcribe.types.bad_request_exception_reason

        out["Reason"] = (
            capo_transcribe.types.bad_request_exception_reason.serialize_cbor(
                value["reason"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> BadRequestException_:
    out: BadRequestException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Reason") is not None:
        import capo_transcribe.types.bad_request_exception_reason

        out["reason"] = (
            capo_transcribe.types.bad_request_exception_reason.deserialize_cbor(
                data["Reason"]
            )
        )
    return out


class BadRequestException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.transcribe#BadRequestException``."""

    code: str | None = "BadRequestException"

    def __init__(
        self,
        data: BadRequestException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="BadRequestException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "BadRequestException":
        return cls(deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "BadRequestException":
        return cls(deserialize_cbor(data), message, response=response)
