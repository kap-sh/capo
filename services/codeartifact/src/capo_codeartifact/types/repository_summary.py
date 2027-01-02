"""Generated from Smithy shape ``com.amazonaws.codeartifact#RepositorySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.account_id
    import capo_codeartifact.types.arn
    import capo_codeartifact.types.description
    import capo_codeartifact.types.domain_name
    import capo_codeartifact.types.repository_name
    import capo_codeartifact.types.timestamp


class RepositorySummary(TypedDict, closed=True):
    name: NotRequired["capo_codeartifact.types.repository_name.RepositoryName"]
    """<p> The name of the repository. </p>"""
    administrator_account: NotRequired["capo_codeartifact.types.account_id.AccountId"]
    """<p> The Amazon Web Services account ID that manages the repository. </p>"""
    domain_name: NotRequired["capo_codeartifact.types.domain_name.DomainName"]
    """<p> The name of the domain that contains the repository. </p>"""
    domain_owner: NotRequired["capo_codeartifact.types.account_id.AccountId"]
    """<p> The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. </p>"""
    arn: NotRequired["capo_codeartifact.types.arn.Arn"]
    """<p> The ARN of the repository. </p>"""
    description: NotRequired["capo_codeartifact.types.description.Description"]
    """<p> The description of the repository. </p>"""
    created_time: NotRequired["capo_codeartifact.types.timestamp.Timestamp"]
    """<p>A timestamp that represents the date and time the repository was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RepositorySummary:
    out: RepositorySummary = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("administratorAccount") is not None:
        out["administrator_account"] = data["administratorAccount"]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("domainOwner") is not None:
        out["domain_owner"] = data["domainOwner"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("createdTime") is not None:
        import capo_codeartifact.types.timestamp

        out["created_time"] = capo_codeartifact.types.timestamp._deserialize_json(
            data["createdTime"]
        )
    return out
