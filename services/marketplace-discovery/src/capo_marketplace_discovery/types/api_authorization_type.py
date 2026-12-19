"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiAuthorizationType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of authorization supported by an API endpoint.</p> <dl> <dt>API_KEY</dt> <dd> <p>API key-based authorization.</p> </dd> <dt>OAUTH2</dt> <dd> <p>OAuth 2.0-based authorization.</p> </dd> <dt>PAYMENT_TOKEN</dt> <dd> <p>Payment token-based authorization for transactions that AI agents initiate.</p> </dd> </dl>"""
ApiAuthorizationType: TypeAlias = Literal[
    "API_KEY",
    "OAUTH2",
    "PAYMENT_TOKEN",
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiAuthorizationType) -> str:
    return value


def deserialize_json(data: str) -> ApiAuthorizationType:
    return cast(ApiAuthorizationType, data)
