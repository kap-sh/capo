"""Generated from Smithy shape ``com.amazonaws.ssooidc#UnsupportedGrantTypeException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sso_oidc.errors import ServiceError

if TYPE_CHECKING:
    import capo_sso_oidc.types.error
    import capo_sso_oidc.types.error_description


class UnsupportedGrantTypeException_(TypedDict, closed=True):
    error: NotRequired["capo_sso_oidc.types.error.Error"]
    """<p>Single error code. For this exception the value will be <code>unsupported_grant_type</code>.</p>"""
    error_description: NotRequired[
        "capo_sso_oidc.types.error_description.ErrorDescription"
    ]
    """<p>Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnsupportedGrantTypeException_:
    out: UnsupportedGrantTypeException_ = {}  # type: ignore[typeddict-item]
    if data.get("error") is not None:
        out["error"] = data["error"]
    if data.get("error_description") is not None:
        out["error_description"] = data["error_description"]
    return out


class UnsupportedGrantTypeException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.ssooidc#UnsupportedGrantTypeException``."""

    code: str | None = "UnsupportedGrantTypeException"

    def __init__(
        self,
        data: UnsupportedGrantTypeException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="UnsupportedGrantTypeException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "UnsupportedGrantTypeException":
        return cls(_deserialize_json(data), message, response=response)
