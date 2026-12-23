"""Generated from Smithy shape ``com.amazonaws.continuum#GitHubConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.git_hub_access_token
    import capo_continuum.types.git_hub_authorization_configuration
    import capo_continuum.types.git_hub_organization_name


class GitHubConfiguration(TypedDict, closed=True):
    authorization: NotRequired[
        "capo_continuum.types.git_hub_authorization_configuration.GitHubAuthorizationConfiguration"
    ]
    """<p>OAuth authorization used to establish the integration. Optional when <code>accessToken</code> is set. Set exactly one of <code>authorization</code> and <code>accessToken</code>. Not returned on read operations.</p>"""
    organization_name: NotRequired[
        "capo_continuum.types.git_hub_organization_name.GitHubOrganizationName"
    ]
    """<p>Optional name of the GitHub organization to associate with the integration. If omitted, the integration is associated with the authenticated user's personal account.</p>"""
    access_token: NotRequired[
        "capo_continuum.types.git_hub_access_token.GitHubAccessToken"
    ]
    """<p>A GitHub access token used to establish the integration in place of <code>authorization</code>. Set exactly one of <code>authorization</code> and <code>accessToken</code>. Requires <code>organizationName</code>. Write-only; not stored or returned after creation.</p> <p>Use a fine-grained personal access token that an owner of the GitHub organization created, with read access to Organization Administration. The Continuum GitHub App must be installed on the organization.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GitHubConfiguration) -> dict:
    out: dict = {}
    if "authorization" in value:
        import capo_continuum.types.git_hub_authorization_configuration

        out["authorization"] = (
            capo_continuum.types.git_hub_authorization_configuration.serialize_json(
                value["authorization"]
            )
        )
    if "organization_name" in value:
        out["organizationName"] = value["organization_name"]
    if "access_token" in value:
        out["accessToken"] = value["access_token"]
    return out


def deserialize_json(data: dict) -> GitHubConfiguration:
    out: GitHubConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("authorization") is not None:
        import capo_continuum.types.git_hub_authorization_configuration

        out["authorization"] = (
            capo_continuum.types.git_hub_authorization_configuration.deserialize_json(
                data["authorization"]
            )
        )
    if data.get("organizationName") is not None:
        out["organization_name"] = data["organizationName"]
    if data.get("accessToken") is not None:
        out["access_token"] = data["accessToken"]
    return out


def redact_sensitive(value: GitHubConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authorization" in value:
        import capo_continuum.types.git_hub_authorization_configuration

        out["authorization"] = (
            capo_continuum.types.git_hub_authorization_configuration.redact_sensitive(
                value["authorization"]
            )
        )
    if "access_token" in value:
        out["access_token"] = "*** Sensitive Data Redacted ***"
    return out
