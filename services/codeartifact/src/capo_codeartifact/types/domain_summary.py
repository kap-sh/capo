"""Generated from Smithy shape ``com.amazonaws.codeartifact#DomainSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.account_id
    import capo_codeartifact.types.arn
    import capo_codeartifact.types.domain_name
    import capo_codeartifact.types.domain_status
    import capo_codeartifact.types.timestamp


class DomainSummary(TypedDict, closed=True):
    name: NotRequired["capo_codeartifact.types.domain_name.DomainName"]
    """<p> The name of the domain. </p>"""
    owner: NotRequired["capo_codeartifact.types.account_id.AccountId"]
    """<p> The 12-digit account number of the Amazon Web Services account that owns the domain. It does not include dashes or spaces. </p>"""
    arn: NotRequired["capo_codeartifact.types.arn.Arn"]
    """<p> The ARN of the domain. </p>"""
    status: NotRequired["capo_codeartifact.types.domain_status.DomainStatus"]
    """<p> A string that contains the status of the domain. </p>"""
    created_time: NotRequired["capo_codeartifact.types.timestamp.Timestamp"]
    """<p> A timestamp that contains the date and time the domain was created. </p>"""
    encryption_key: NotRequired["capo_codeartifact.types.arn.Arn"]
    """<p> The key used to encrypt the domain. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainSummary:
    out: DomainSummary = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("owner") is not None:
        out["owner"] = data["owner"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("status") is not None:
        import capo_codeartifact.types.domain_status

        out["status"] = capo_codeartifact.types.domain_status._deserialize_json(
            data["status"]
        )
    if data.get("createdTime") is not None:
        import capo_codeartifact.types.timestamp

        out["created_time"] = capo_codeartifact.types.timestamp._deserialize_json(
            data["createdTime"]
        )
    if data.get("encryptionKey") is not None:
        out["encryption_key"] = data["encryptionKey"]
    return out
