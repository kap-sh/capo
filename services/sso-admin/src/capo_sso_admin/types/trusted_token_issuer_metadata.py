"""Generated from Smithy shape ``com.amazonaws.ssoadmin#TrustedTokenIssuerMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.trusted_token_issuer_arn
    import capo_sso_admin.types.trusted_token_issuer_name
    import capo_sso_admin.types.trusted_token_issuer_type


class TrustedTokenIssuerMetadata(TypedDict, closed=True):
    trusted_token_issuer_arn: NotRequired[
        "capo_sso_admin.types.trusted_token_issuer_arn.TrustedTokenIssuerArn"
    ]
    """<p>The ARN of the trusted token issuer configuration in the instance of IAM Identity Center.</p>"""
    name: NotRequired[
        "capo_sso_admin.types.trusted_token_issuer_name.TrustedTokenIssuerName"
    ]
    """<p>The name of the trusted token issuer configuration in the instance of IAM Identity Center.</p>"""
    trusted_token_issuer_type: NotRequired[
        "capo_sso_admin.types.trusted_token_issuer_type.TrustedTokenIssuerType"
    ]
    """<p>The type of trusted token issuer.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrustedTokenIssuerMetadata:
    out: TrustedTokenIssuerMetadata = {}  # type: ignore[typeddict-item]
    if data.get("TrustedTokenIssuerArn") is not None:
        out["trusted_token_issuer_arn"] = data["TrustedTokenIssuerArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("TrustedTokenIssuerType") is not None:
        import capo_sso_admin.types.trusted_token_issuer_type

        out["trusted_token_issuer_type"] = (
            capo_sso_admin.types.trusted_token_issuer_type._deserialize_aws_json_1_1(
                data["TrustedTokenIssuerType"]
            )
        )
    return out
