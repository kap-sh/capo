"""Generated from Smithy shape ``com.amazonaws.lambdamicrovms#TokenParts``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_lambda_microvms.types.auth_token_key
    import capo_lambda_microvms.types.auth_token_value

TokenParts: TypeAlias = dict[
    "capo_lambda_microvms.types.auth_token_key.AuthTokenKey",
    "capo_lambda_microvms.types.auth_token_value.AuthTokenValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TokenParts:
    out: TokenParts = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out


def _redact_sensitive(value: TokenParts) -> dict[str, Any]:
    return dict.fromkeys(value, "*** Sensitive Data Redacted ***")
