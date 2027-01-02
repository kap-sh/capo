"""Generated from Smithy shape ``com.amazonaws.lambdamicrovms#CreateMicrovmShellAuthTokenResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda_microvms.types.token_parts


class CreateMicrovmShellAuthTokenResponse(TypedDict, closed=True):
    auth_token: "capo_lambda_microvms.types.token_parts.TokenParts"
    """<p>The generated shell authentication token key-value pairs for accessing the MicroVM.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateMicrovmShellAuthTokenResponse:
    out: CreateMicrovmShellAuthTokenResponse = {}  # type: ignore[typeddict-item]
    if data.get("authToken") is not None:
        import capo_lambda_microvms.types.token_parts

        out["auth_token"] = capo_lambda_microvms.types.token_parts._deserialize_json(
            data["authToken"]
        )
    else:
        out["auth_token"] = {}
    return out


def _redact_sensitive(value: CreateMicrovmShellAuthTokenResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "auth_token" in value:
        import capo_lambda_microvms.types.token_parts

        out["auth_token"] = capo_lambda_microvms.types.token_parts._redact_sensitive(
            value["auth_token"]
        )
    return out
