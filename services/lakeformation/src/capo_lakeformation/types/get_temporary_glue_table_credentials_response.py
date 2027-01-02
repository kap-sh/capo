"""Generated from Smithy shape ``com.amazonaws.lakeformation#GetTemporaryGlueTableCredentialsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.access_key_id_string
    import capo_lakeformation.types.expiration_timestamp
    import capo_lakeformation.types.path_string_list
    import capo_lakeformation.types.secret_access_key_string
    import capo_lakeformation.types.session_token_string


class GetTemporaryGlueTableCredentialsResponse(TypedDict, closed=True):
    access_key_id: NotRequired[
        "capo_lakeformation.types.access_key_id_string.AccessKeyIdString"
    ]
    """<p>The access key ID for the temporary credentials.</p>"""
    secret_access_key: NotRequired[
        "capo_lakeformation.types.secret_access_key_string.SecretAccessKeyString"
    ]
    """<p>The secret key for the temporary credentials.</p>"""
    session_token: NotRequired[
        "capo_lakeformation.types.session_token_string.SessionTokenString"
    ]
    """<p>The session token for the temporary credentials.</p>"""
    expiration: NotRequired[
        "capo_lakeformation.types.expiration_timestamp.ExpirationTimestamp"
    ]
    """<p>The date and time when the temporary credentials expire.</p>"""
    vended_s3_path: NotRequired[
        "capo_lakeformation.types.path_string_list.PathStringList"
    ]
    """<p>The Amazon S3 path for the temporary credentials.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTemporaryGlueTableCredentialsResponse:
    out: GetTemporaryGlueTableCredentialsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccessKeyId") is not None:
        out["access_key_id"] = data["AccessKeyId"]
    if data.get("SecretAccessKey") is not None:
        out["secret_access_key"] = data["SecretAccessKey"]
    if data.get("SessionToken") is not None:
        out["session_token"] = data["SessionToken"]
    if data.get("Expiration") is not None:
        import capo_lakeformation.types.expiration_timestamp

        out["expiration"] = (
            capo_lakeformation.types.expiration_timestamp._deserialize_json(
                data["Expiration"]
            )
        )
    if data.get("VendedS3Path") is not None:
        import capo_lakeformation.types.path_string_list

        out["vended_s3_path"] = (
            capo_lakeformation.types.path_string_list._deserialize_json(
                data["VendedS3Path"]
            )
        )
    return out
