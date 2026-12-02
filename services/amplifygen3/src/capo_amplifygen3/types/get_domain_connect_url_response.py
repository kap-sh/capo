"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetDomainConnectUrlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.domain_connect_provider_display_name
    import capo_amplifygen3.types.domain_connect_provider_id
    import capo_amplifygen3.types.domain_connect_redirect_url
    import capo_amplifygen3.types.domain_connect_status


class GetDomainConnectUrlResponse(TypedDict, closed=True):
    status: "capo_amplifygen3.types.domain_connect_status.DomainConnectStatus"
    """<p>Whether one-click setup is available for the domain's registrar.</p>"""
    signed_redirect_url: NotRequired[
        "capo_amplifygen3.types.domain_connect_redirect_url.DomainConnectRedirectUrl"
    ]
    """<p>The signed URL that starts the registrar setup. Present only when one-click setup is available.</p>"""
    provider_id: NotRequired[
        "capo_amplifygen3.types.domain_connect_provider_id.DomainConnectProviderId"
    ]
    """<p>The identifier of the domain's registrar.</p>"""
    provider_display_name: NotRequired[
        "capo_amplifygen3.types.domain_connect_provider_display_name.DomainConnectProviderDisplayName"
    ]
    """<p>The display name of the domain's registrar.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDomainConnectUrlResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.domain_connect_status

    out["Status"] = capo_amplifygen3.types.domain_connect_status.serialize_json(
        value["status"]
    )
    if "signed_redirect_url" in value:
        out["SignedRedirectUrl"] = value["signed_redirect_url"]
    if "provider_id" in value:
        out["ProviderId"] = value["provider_id"]
    if "provider_display_name" in value:
        out["ProviderDisplayName"] = value["provider_display_name"]
    return out


def deserialize_json(data: dict) -> GetDomainConnectUrlResponse:
    out: GetDomainConnectUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.domain_connect_status

        out["status"] = capo_amplifygen3.types.domain_connect_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.domain_connect_status.DomainConnectStatus", ""
        )
    if data.get("SignedRedirectUrl") is not None:
        out["signed_redirect_url"] = data["SignedRedirectUrl"]
    if data.get("ProviderId") is not None:
        out["provider_id"] = data["ProviderId"]
    if data.get("ProviderDisplayName") is not None:
        out["provider_display_name"] = data["ProviderDisplayName"]
    return out
