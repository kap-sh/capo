"""Generated from Smithy shape ``com.amazonaws.snowball#Ec2RequestFailedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_snowball.errors import ServiceError

if TYPE_CHECKING:
    import capo_snowball.types.string


class Ec2RequestFailedException_(TypedDict, closed=True):
    message: NotRequired["capo_snowball.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Ec2RequestFailedException_:
    out: Ec2RequestFailedException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Ec2RequestFailedException_:
    out: Ec2RequestFailedException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class Ec2RequestFailedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.snowball#Ec2RequestFailedException``."""

    code: str | None = "Ec2RequestFailedException"

    def __init__(
        self,
        data: Ec2RequestFailedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="Ec2RequestFailedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "Ec2RequestFailedException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "Ec2RequestFailedException":
        return cls(_deserialize_cbor(data), message, response=response)
