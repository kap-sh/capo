"""Generated from Smithy shape ``com.amazonaws.organizations#ListDelegatedServicesForAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.delegated_services
    import capo_organizations.types.next_token


class ListDelegatedServicesForAccountResponse(TypedDict, closed=True):
    delegated_services: NotRequired[
        "capo_organizations.types.delegated_services.DelegatedServices"
    ]
    """<p>The services for which the account is a delegated administrator.</p>"""
    next_token: NotRequired["capo_organizations.types.next_token.NextToken"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDelegatedServicesForAccountResponse:
    out: ListDelegatedServicesForAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("DelegatedServices") is not None:
        import capo_organizations.types.delegated_services

        out["delegated_services"] = (
            capo_organizations.types.delegated_services._deserialize_aws_json_1_1(
                data["DelegatedServices"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
