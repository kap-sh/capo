"""Generated from Smithy shape ``com.amazonaws.quicksight#OAuthClientApplicationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.data_source_type
    import capo_quicksight.types.o_auth_client_application_id
    import capo_quicksight.types.o_auth_client_authentication_type
    import capo_quicksight.types.resource_name
    import capo_quicksight.types.timestamp
    import capo_quicksight.types.vpc_connection_properties


class OAuthClientApplicationSummary(TypedDict, closed=True):
    o_auth_client_application_id: NotRequired[
        "capo_quicksight.types.o_auth_client_application_id.OAuthClientApplicationId"
    ]
    """<p>The ID of the OAuthClientApplication. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    name: NotRequired["capo_quicksight.types.resource_name.ResourceName"]
    """<p>The display name of the OAuthClientApplication.</p>"""
    o_auth_client_authentication_type: NotRequired[
        "capo_quicksight.types.o_auth_client_authentication_type.OAuthClientAuthenticationType"
    ]
    """<p>The OAuth client authentication type used by the OAuthClientApplication. Valid values are <code>TOKEN</code>.</p>"""
    data_source_type: NotRequired[
        "capo_quicksight.types.data_source_type.DataSourceType"
    ]
    """<p>The type of data source that the OAuthClientApplication is used with. Valid values are <code>SNOWFLAKE</code>.</p>"""
    identity_provider_vpc_connection_properties: NotRequired[
        "capo_quicksight.types.vpc_connection_properties.VpcConnectionProperties"
    ]
    created_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that the OAuthClientApplication was created.</p>"""
    last_updated_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that the OAuthClientApplication was last updated.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the OAuthClientApplication.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OAuthClientApplicationSummary:
    out: OAuthClientApplicationSummary = {}  # type: ignore[typeddict-item]
    if data.get("OAuthClientApplicationId") is not None:
        out["o_auth_client_application_id"] = data["OAuthClientApplicationId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("OAuthClientAuthenticationType") is not None:
        import capo_quicksight.types.o_auth_client_authentication_type

        out["o_auth_client_authentication_type"] = (
            capo_quicksight.types.o_auth_client_authentication_type._deserialize_json(
                data["OAuthClientAuthenticationType"]
            )
        )
    if data.get("DataSourceType") is not None:
        import capo_quicksight.types.data_source_type

        out["data_source_type"] = (
            capo_quicksight.types.data_source_type._deserialize_json(
                data["DataSourceType"]
            )
        )
    if data.get("IdentityProviderVpcConnectionProperties") is not None:
        import capo_quicksight.types.vpc_connection_properties

        out["identity_provider_vpc_connection_properties"] = (
            capo_quicksight.types.vpc_connection_properties._deserialize_json(
                data["IdentityProviderVpcConnectionProperties"]
            )
        )
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["created_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["last_updated_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["LastUpdatedTime"]
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
