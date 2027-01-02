"""Generated from Smithy shape ``com.amazonaws.licensemanager#GetAccessTokenRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.max_size3_string_list
    import capo_license_manager.types.token_string


class GetAccessTokenRequest(TypedDict, closed=True):
    token: "capo_license_manager.types.token_string.TokenString"
    """<p>Refresh token, encoded as a JWT token.</p>"""
    token_properties: NotRequired[
        "capo_license_manager.types.max_size3_string_list.MaxSize3StringList"
    ]
    """<p>Token properties to validate against those present in the JWT token.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetAccessTokenRequest) -> dict:
    out: dict = {}
    out["Token"] = value["token"]
    if "token_properties" in value:
        import capo_license_manager.types.max_size3_string_list

        out["TokenProperties"] = (
            capo_license_manager.types.max_size3_string_list._serialize_aws_json_1_1(
                value["token_properties"]
            )
        )
    return out
