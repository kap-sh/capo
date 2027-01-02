"""Generated from Smithy shape ``com.amazonaws.codeartifact#GetRepositoryPermissionsPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.account_id
    import capo_codeartifact.types.domain_name
    import capo_codeartifact.types.repository_name


class GetRepositoryPermissionsPolicyRequest(TypedDict, closed=True):
    domain: "capo_codeartifact.types.domain_name.DomainName"
    """<p> The name of the domain containing the repository whose associated resource policy is to be retrieved. </p>"""
    domain_owner: NotRequired["capo_codeartifact.types.account_id.AccountId"]
    """<p> The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. </p>"""
    repository: "capo_codeartifact.types.repository_name.RepositoryName"
    """<p> The name of the repository whose associated resource policy is to be retrieved. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetRepositoryPermissionsPolicyRequest) -> dict:
    out: dict = {}
    return out
