"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#ListServicePrincipalNamesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.next_token
    import capo_pca_connector_ad.types.service_principal_name_list


class ListServicePrincipalNamesResponse(TypedDict, closed=True):
    service_principal_names: NotRequired[
        "capo_pca_connector_ad.types.service_principal_name_list.ServicePrincipalNameList"
    ]
    """<p>The service principal name, if any, that the connector uses to authenticate with Active Directory.</p>"""
    next_token: NotRequired["capo_pca_connector_ad.types.next_token.NextToken"]
    """<p>Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the <code>NextToken</code> parameter from the response you just received.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListServicePrincipalNamesResponse:
    out: ListServicePrincipalNamesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ServicePrincipalNames") is not None:
        import capo_pca_connector_ad.types.service_principal_name_list

        out["service_principal_names"] = (
            capo_pca_connector_ad.types.service_principal_name_list._deserialize_json(
                data["ServicePrincipalNames"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
