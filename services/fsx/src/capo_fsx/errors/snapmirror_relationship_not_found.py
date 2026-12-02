"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipNotFound``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_fsx.errors import ServiceError

if TYPE_CHECKING:
    import capo_fsx.types.error_message


class SnapmirrorRelationshipNotFound_(TypedDict, closed=True):
    message: NotRequired["capo_fsx.types.error_message.ErrorMessage"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorRelationshipNotFound_) -> dict:
    out: dict = {}
    if "message" in value:
        out["Message"] = value["message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SnapmirrorRelationshipNotFound_:
    out: SnapmirrorRelationshipNotFound_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class SnapmirrorRelationshipNotFound(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipNotFound``."""

    code: str | None = "SnapmirrorRelationshipNotFound"

    def __init__(
        self,
        data: SnapmirrorRelationshipNotFound_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="SnapmirrorRelationshipNotFound",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "SnapmirrorRelationshipNotFound":
        return cls(deserialize_aws_json_1_1(data), message, response=response)
