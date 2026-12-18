"""Generated from Smithy shape ``com.amazonaws.codeartifact#GetRepositoryEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.account_id
    import capo_codeartifact.types.domain_name
    import capo_codeartifact.types.endpoint_type
    import capo_codeartifact.types.package_format
    import capo_codeartifact.types.repository_name


class GetRepositoryEndpointRequest(TypedDict, closed=True):
    domain: "capo_codeartifact.types.domain_name.DomainName"
    """<p> The name of the domain that contains the repository. </p>"""
    domain_owner: NotRequired["capo_codeartifact.types.account_id.AccountId"]
    """<p> The 12-digit account number of the Amazon Web Services account that owns the domain that contains the repository. It does not include dashes or spaces. </p>"""
    repository: "capo_codeartifact.types.repository_name.RepositoryName"
    """<p> The name of the repository. </p>"""
    format: "capo_codeartifact.types.package_format.PackageFormat"
    """<p> Returns which endpoint of a repository to return. A repository has one endpoint for each package format. </p>"""
    endpoint_type: NotRequired["capo_codeartifact.types.endpoint_type.EndpointType"]
    """<p>A string that specifies the type of endpoint.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRepositoryEndpointRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRepositoryEndpointRequest:
    out: GetRepositoryEndpointRequest = {}  # type: ignore[typeddict-item]
    if data.get("domain") is not None:
        out["domain"] = data["domain"]
    else:
        out["domain"] = ""
    if data.get("domainOwner") is not None:
        out["domain_owner"] = data["domainOwner"]
    if data.get("repository") is not None:
        out["repository"] = data["repository"]
    else:
        out["repository"] = ""
    if data.get("format") is not None:
        import capo_codeartifact.types.package_format

        out["format"] = capo_codeartifact.types.package_format.deserialize_json(
            data["format"]
        )
    else:
        import typing

        out["format"] = typing.cast(
            "capo_codeartifact.types.package_format.PackageFormat", ""
        )
    if data.get("endpointType") is not None:
        import capo_codeartifact.types.endpoint_type

        out["endpoint_type"] = capo_codeartifact.types.endpoint_type.deserialize_json(
            data["endpointType"]
        )
    return out
