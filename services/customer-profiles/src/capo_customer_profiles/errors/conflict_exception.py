"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ConflictException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_customer_profiles.errors import ServiceError

if TYPE_CHECKING:
    import capo_customer_profiles.types.message
    import capo_customer_profiles.types.string1_to255


class ConflictException_(TypedDict, closed=True):
    message: "capo_customer_profiles.types.message.message"
    resource_id: NotRequired["capo_customer_profiles.types.string1_to255.string1To255"]
    """<p>The identifier of the resource that caused the conflict, if available.</p>"""
    resource_type: NotRequired[
        "capo_customer_profiles.types.string1_to255.string1To255"
    ]
    """<p>The type of the resource that caused the conflict, if available.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ConflictException_) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    if "resource_id" in value:
        out["ResourceId"] = value["resource_id"]
    if "resource_type" in value:
        out["ResourceType"] = value["resource_type"]
    return out


def deserialize_json(data: dict) -> ConflictException_:
    out: ConflictException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    return out


class ConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.customerprofiles#ConflictException``."""

    code: str | None = "ConflictException"

    def __init__(
        self,
        data: ConflictException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ConflictException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConflictException":
        return cls(deserialize_json(data), message, response=response)
