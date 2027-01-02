"""Generated from Smithy shape ``com.amazonaws.licensemanager#CreateTokenResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.string
    import capo_license_manager.types.token_string
    import capo_license_manager.types.token_type


class CreateTokenResponse(TypedDict, closed=True):
    token_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token ID.</p>"""
    token_type: NotRequired["capo_license_manager.types.token_type.TokenType"]
    """<p>Token type.</p>"""
    token: NotRequired["capo_license_manager.types.token_string.TokenString"]
    """<p>Refresh token, encoded as a JWT token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateTokenResponse:
    out: CreateTokenResponse = {}  # type: ignore[typeddict-item]
    if data.get("TokenId") is not None:
        out["token_id"] = data["TokenId"]
    if data.get("TokenType") is not None:
        import capo_license_manager.types.token_type

        out["token_type"] = (
            capo_license_manager.types.token_type._deserialize_aws_json_1_1(
                data["TokenType"]
            )
        )
    if data.get("Token") is not None:
        out["token"] = data["Token"]
    return out
