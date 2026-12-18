"""Generated from Smithy shape ``com.amazonaws.amplify#DeleteDomainAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.app_id
    import capo_amplify.types.domain_name


class DeleteDomainAssociationRequest(TypedDict, closed=True):
    app_id: "capo_amplify.types.app_id.AppId"
    """<p> The unique id for an Amplify app. </p>"""
    domain_name: "capo_amplify.types.domain_name.DomainName"
    """<p> The name of the domain. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteDomainAssociationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteDomainAssociationRequest:
    out: DeleteDomainAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    else:
        out["domain_name"] = ""
    return out
