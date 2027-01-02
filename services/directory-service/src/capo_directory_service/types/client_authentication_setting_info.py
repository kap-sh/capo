"""Generated from Smithy shape ``com.amazonaws.directoryservice#ClientAuthenticationSettingInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.client_authentication_status
    import capo_directory_service.types.client_authentication_type
    import capo_directory_service.types.last_updated_date_time


class ClientAuthenticationSettingInfo(TypedDict, closed=True):
    type: NotRequired[
        "capo_directory_service.types.client_authentication_type.ClientAuthenticationType"
    ]
    """<p>The type of client authentication for the specified directory. If no type is specified, a list of all client authentication types that are supported for the directory is retrieved. </p>"""
    status: NotRequired[
        "capo_directory_service.types.client_authentication_status.ClientAuthenticationStatus"
    ]
    """<p>Whether the client authentication type is enabled or disabled for the specified directory.</p>"""
    last_updated_date_time: NotRequired[
        "capo_directory_service.types.last_updated_date_time.LastUpdatedDateTime"
    ]
    """<p>The date and time when the status of the client authentication type was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClientAuthenticationSettingInfo:
    out: ClientAuthenticationSettingInfo = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_directory_service.types.client_authentication_type

        out["type"] = (
            capo_directory_service.types.client_authentication_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("Status") is not None:
        import capo_directory_service.types.client_authentication_status

        out["status"] = (
            capo_directory_service.types.client_authentication_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("LastUpdatedDateTime") is not None:
        import capo_directory_service.types.last_updated_date_time

        out["last_updated_date_time"] = (
            capo_directory_service.types.last_updated_date_time._deserialize_aws_json_1_1(
                data["LastUpdatedDateTime"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ClientAuthenticationSettingInfo:
    out: ClientAuthenticationSettingInfo = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_directory_service.types.client_authentication_type

        out["type"] = (
            capo_directory_service.types.client_authentication_type._deserialize_cbor(
                data["Type"]
            )
        )
    if data.get("Status") is not None:
        import capo_directory_service.types.client_authentication_status

        out["status"] = (
            capo_directory_service.types.client_authentication_status._deserialize_cbor(
                data["Status"]
            )
        )
    if data.get("LastUpdatedDateTime") is not None:
        import capo_directory_service.types.last_updated_date_time

        out["last_updated_date_time"] = (
            capo_directory_service.types.last_updated_date_time._deserialize_cbor(
                data["LastUpdatedDateTime"]
            )
        )
    return out
