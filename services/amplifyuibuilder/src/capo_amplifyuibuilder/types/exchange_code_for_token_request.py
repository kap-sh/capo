"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ExchangeCodeForTokenRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.exchange_code_for_token_request_body
    import capo_amplifyuibuilder.types.token_providers


class ExchangeCodeForTokenRequest(TypedDict, closed=True):
    provider: "capo_amplifyuibuilder.types.token_providers.TokenProviders"
    """<p>The third-party provider for the token. The only valid value is <code>figma</code>.</p>"""
    request: "capo_amplifyuibuilder.types.exchange_code_for_token_request_body.ExchangeCodeForTokenRequestBody"
    """<p>Describes the configuration of the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExchangeCodeForTokenRequest) -> dict:
    out: dict = {}
    import capo_amplifyuibuilder.types.exchange_code_for_token_request_body

    out["request"] = (
        capo_amplifyuibuilder.types.exchange_code_for_token_request_body._serialize_json(
            value["request"]
        )
    )
    return out


def _redact_sensitive(value: ExchangeCodeForTokenRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "request" in value:
        import capo_amplifyuibuilder.types.exchange_code_for_token_request_body

        out["request"] = (
            capo_amplifyuibuilder.types.exchange_code_for_token_request_body._redact_sensitive(
                value["request"]
            )
        )
    return out
