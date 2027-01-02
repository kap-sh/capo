"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#LicenseServerEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_license_manager_user_subscriptions.types.arn
    import capo_license_manager_user_subscriptions.types.license_server_endpoint_id
    import capo_license_manager_user_subscriptions.types.license_server_endpoint_provisioning_status
    import capo_license_manager_user_subscriptions.types.license_server_list
    import capo_license_manager_user_subscriptions.types.server_endpoint
    import capo_license_manager_user_subscriptions.types.server_type


class LicenseServerEndpoint(TypedDict, closed=True):
    identity_provider_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the identity provider that's associated with the RDS license server endpoint.</p>"""
    server_type: NotRequired[
        "capo_license_manager_user_subscriptions.types.server_type.ServerType"
    ]
    """<p>The type of license server.</p>"""
    server_endpoint: NotRequired[
        "capo_license_manager_user_subscriptions.types.server_endpoint.ServerEndpoint"
    ]
    """<p>The <code>ServerEndpoint</code> resource contains the network address of the RDS license server endpoint.</p>"""
    status_message: NotRequired["str"]
    """<p>The message associated with the provisioning status, if there is one.</p>"""
    license_server_endpoint_id: NotRequired[
        "capo_license_manager_user_subscriptions.types.license_server_endpoint_id.LicenseServerEndpointId"
    ]
    """<p>The ID of the license server endpoint.</p>"""
    license_server_endpoint_arn: NotRequired[
        "capo_license_manager_user_subscriptions.types.arn.Arn"
    ]
    """<p>The ARN of the <code>ServerEndpoint</code> resource for the RDS license server.</p>"""
    license_server_endpoint_provisioning_status: NotRequired[
        "capo_license_manager_user_subscriptions.types.license_server_endpoint_provisioning_status.LicenseServerEndpointProvisioningStatus"
    ]
    """<p>The current state of the provisioning process for the RDS license server endpoint</p>"""
    license_servers: NotRequired[
        "capo_license_manager_user_subscriptions.types.license_server_list.LicenseServerList"
    ]
    """<p>An array of <code>LicenseServer</code> resources that represent the license servers that are accessed through this endpoint.</p>"""
    creation_time: NotRequired["datetime.datetime"]
    """<p>The timestamp when License Manager created the license server endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LicenseServerEndpoint:
    out: LicenseServerEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("IdentityProviderArn") is not None:
        out["identity_provider_arn"] = data["IdentityProviderArn"]
    if data.get("ServerType") is not None:
        out["server_type"] = data["ServerType"]
    if data.get("ServerEndpoint") is not None:
        import capo_license_manager_user_subscriptions.types.server_endpoint

        out["server_endpoint"] = (
            capo_license_manager_user_subscriptions.types.server_endpoint._deserialize_json(
                data["ServerEndpoint"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("LicenseServerEndpointId") is not None:
        out["license_server_endpoint_id"] = data["LicenseServerEndpointId"]
    if data.get("LicenseServerEndpointArn") is not None:
        out["license_server_endpoint_arn"] = data["LicenseServerEndpointArn"]
    if data.get("LicenseServerEndpointProvisioningStatus") is not None:
        out["license_server_endpoint_provisioning_status"] = data[
            "LicenseServerEndpointProvisioningStatus"
        ]
    if data.get("LicenseServers") is not None:
        import capo_license_manager_user_subscriptions.types.license_server_list

        out["license_servers"] = (
            capo_license_manager_user_subscriptions.types.license_server_list._deserialize_json(
                data["LicenseServers"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_license_manager_user_subscriptions.types._prelude.timestamp

        out["creation_time"] = (
            capo_license_manager_user_subscriptions.types._prelude.timestamp._deserialize_json(
                data["CreationTime"]
            )
        )
    return out
