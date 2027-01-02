"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#GetServicePrincipalNameResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.service_principal_name


class GetServicePrincipalNameResponse(TypedDict, closed=True):
    service_principal_name: NotRequired[
        "capo_pca_connector_ad.types.service_principal_name.ServicePrincipalName"
    ]
    """<p>The service principal name that the connector uses to authenticate with Active Directory.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetServicePrincipalNameResponse:
    out: GetServicePrincipalNameResponse = {}  # type: ignore[typeddict-item]
    if data.get("ServicePrincipalName") is not None:
        import capo_pca_connector_ad.types.service_principal_name

        out["service_principal_name"] = (
            capo_pca_connector_ad.types.service_principal_name._deserialize_json(
                data["ServicePrincipalName"]
            )
        )
    return out
