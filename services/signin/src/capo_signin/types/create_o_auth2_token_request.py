"""Generated from Smithy shape ``com.amazonaws.signin#CreateOAuth2TokenRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_signin.types.create_o_auth2_token_request_body


class CreateOAuth2TokenRequest(TypedDict, closed=True):
    token_input: "capo_signin.types.create_o_auth2_token_request_body.CreateOAuth2TokenRequestBody"
    """Flattened token operation inputs. The "grant_type" in the request body determines the specific operation."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateOAuth2TokenRequest) -> dict:
    out: dict = {}
    import capo_signin.types.create_o_auth2_token_request_body

    out["tokenInput"] = (
        capo_signin.types.create_o_auth2_token_request_body.serialize_json(
            value["token_input"]
        )
    )
    return out


def redact_sensitive(value: CreateOAuth2TokenRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "token_input" in value:
        import capo_signin.types.create_o_auth2_token_request_body

        out["token_input"] = (
            capo_signin.types.create_o_auth2_token_request_body.redact_sensitive(
                value["token_input"]
            )
        )
    return out
