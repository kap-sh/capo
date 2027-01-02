"""Generated from Smithy shape ``com.amazonaws.ssoadmin#AuthorizedTokenIssuers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.authorized_token_issuer

AuthorizedTokenIssuers: TypeAlias = list[
    "capo_sso_admin.types.authorized_token_issuer.AuthorizedTokenIssuer"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AuthorizedTokenIssuers) -> list:
    import capo_sso_admin.types.authorized_token_issuer

    out: list = []
    for item in value:
        out.append(
            capo_sso_admin.types.authorized_token_issuer._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AuthorizedTokenIssuers:
    import capo_sso_admin.types.authorized_token_issuer

    out: AuthorizedTokenIssuers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sso_admin.types.authorized_token_issuer._deserialize_aws_json_1_1(item)
        )
    return out
