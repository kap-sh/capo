"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#ListLicenseServerEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.license_server_endpoint_list


class ListLicenseServerEndpointsResponse(TypedDict, closed=True):
    license_server_endpoints: NotRequired[
        "capo_license_manager_user_subscriptions.types.license_server_endpoint_list.LicenseServerEndpointList"
    ]
    """<p>An array of <code>LicenseServerEndpoint</code> resources that contain detailed information about the RDS License Servers that meet the request criteria.</p>"""
    next_token: NotRequired["str"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLicenseServerEndpointsResponse:
    out: ListLicenseServerEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseServerEndpoints") is not None:
        import capo_license_manager_user_subscriptions.types.license_server_endpoint_list

        out["license_server_endpoints"] = (
            capo_license_manager_user_subscriptions.types.license_server_endpoint_list._deserialize_json(
                data["LicenseServerEndpoints"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
