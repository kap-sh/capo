"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ListTrustedTokenIssuersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.token
    import capo_sso_admin.types.trusted_token_issuer_list


class ListTrustedTokenIssuersResponse(TypedDict, closed=True):
    trusted_token_issuers: NotRequired[
        "capo_sso_admin.types.trusted_token_issuer_list.TrustedTokenIssuerList"
    ]
    """<p>An array list of the trusted token issuer configurations.</p>"""
    next_token: NotRequired["capo_sso_admin.types.token.Token"]
    """<p>If present, this value indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>. This indicates that this is the last page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTrustedTokenIssuersResponse:
    out: ListTrustedTokenIssuersResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrustedTokenIssuers") is not None:
        import capo_sso_admin.types.trusted_token_issuer_list

        out["trusted_token_issuers"] = (
            capo_sso_admin.types.trusted_token_issuer_list._deserialize_aws_json_1_1(
                data["TrustedTokenIssuers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
