"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ClientMetadataURLType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.date_type
    import capo_cognito_identity_provider.types.metadata_url_type


class ClientMetadataURLType(TypedDict, closed=True):
    url: "capo_cognito_identity_provider.types.metadata_url_type.MetadataURLType"
    """<p>The client metadata document URL.</p>"""
    cached_date: NotRequired["capo_cognito_identity_provider.types.date_type.DateType"]
    """<p>The date and time when Amazon Cognito cached the client metadata document from this URL. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java <code>Date</code> object.</p>"""
    expiration_date: NotRequired[
        "capo_cognito_identity_provider.types.date_type.DateType"
    ]
    """<p>The date and time when the cached client metadata document expires. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java <code>Date</code> object.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ClientMetadataURLType) -> dict:
    out: dict = {}
    out["URL"] = value["url"]
    if "cached_date" in value:
        import capo_cognito_identity_provider.types.date_type

        out["CachedDate"] = (
            capo_cognito_identity_provider.types.date_type.serialize_aws_json_1_1(
                value["cached_date"]
            )
        )
    if "expiration_date" in value:
        import capo_cognito_identity_provider.types.date_type

        out["ExpirationDate"] = (
            capo_cognito_identity_provider.types.date_type.serialize_aws_json_1_1(
                value["expiration_date"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ClientMetadataURLType:
    out: ClientMetadataURLType = {}  # type: ignore[typeddict-item]
    if data.get("URL") is not None:
        out["url"] = data["URL"]
    else:
        out["url"] = ""
    if data.get("CachedDate") is not None:
        import capo_cognito_identity_provider.types.date_type

        out["cached_date"] = (
            capo_cognito_identity_provider.types.date_type.deserialize_aws_json_1_1(
                data["CachedDate"]
            )
        )
    if data.get("ExpirationDate") is not None:
        import capo_cognito_identity_provider.types.date_type

        out["expiration_date"] = (
            capo_cognito_identity_provider.types.date_type.deserialize_aws_json_1_1(
                data["ExpirationDate"]
            )
        )
    return out
