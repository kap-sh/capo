"""Generated from Smithy shape ``com.amazonaws.licensemanager#TokenData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.arn_list
    import capo_license_manager.types.iso8601_date_time
    import capo_license_manager.types.max_size3_string_list
    import capo_license_manager.types.string


class TokenData(TypedDict, closed=True):
    token_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token ID.</p>"""
    token_type: NotRequired["capo_license_manager.types.string.String"]
    """<p>Type of token generated. The supported value is <code>REFRESH_TOKEN</code>.</p>"""
    license_arn: NotRequired["capo_license_manager.types.string.String"]
    """<p>Amazon Resource Name (ARN) of the license.</p>"""
    expiration_time: NotRequired[
        "capo_license_manager.types.iso8601_date_time.ISO8601DateTime"
    ]
    """<p>Token expiration time, in ISO8601-UTC format.</p>"""
    token_properties: NotRequired[
        "capo_license_manager.types.max_size3_string_list.MaxSize3StringList"
    ]
    """<p>Data specified by the caller.</p>"""
    role_arns: NotRequired["capo_license_manager.types.arn_list.ArnList"]
    """<p>Amazon Resource Names (ARN) of the roles included in the token.</p>"""
    status: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token status. The possible values are <code>AVAILABLE</code> and <code>DELETED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TokenData:
    out: TokenData = {}  # type: ignore[typeddict-item]
    if data.get("TokenId") is not None:
        out["token_id"] = data["TokenId"]
    if data.get("TokenType") is not None:
        out["token_type"] = data["TokenType"]
    if data.get("LicenseArn") is not None:
        out["license_arn"] = data["LicenseArn"]
    if data.get("ExpirationTime") is not None:
        out["expiration_time"] = data["ExpirationTime"]
    if data.get("TokenProperties") is not None:
        import capo_license_manager.types.max_size3_string_list

        out["token_properties"] = (
            capo_license_manager.types.max_size3_string_list._deserialize_aws_json_1_1(
                data["TokenProperties"]
            )
        )
    if data.get("RoleArns") is not None:
        import capo_license_manager.types.arn_list

        out["role_arns"] = (
            capo_license_manager.types.arn_list._deserialize_aws_json_1_1(
                data["RoleArns"]
            )
        )
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
