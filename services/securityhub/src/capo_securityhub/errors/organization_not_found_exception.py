"""Generated from Smithy shape ``com.amazonaws.securityhub#OrganizationNotFoundException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_securityhub.errors import ServiceError

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class OrganizationNotFoundException_(TypedDict, closed=True):
    message: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    code: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrganizationNotFoundException_:
    out: OrganizationNotFoundException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    return out


class OrganizationNotFoundException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.securityhub#OrganizationNotFoundException``."""

    code: str | None = "OrganizationNotFoundException"

    def __init__(
        self,
        data: OrganizationNotFoundException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="OrganizationNotFoundException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "OrganizationNotFoundException":
        return cls(_deserialize_json(data), message, response=response)
