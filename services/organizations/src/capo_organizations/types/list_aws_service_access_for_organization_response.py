"""Generated from Smithy shape ``com.amazonaws.organizations#ListAWSServiceAccessForOrganizationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.enabled_service_principals
    import capo_organizations.types.next_token


class ListAWSServiceAccessForOrganizationResponse(TypedDict, closed=True):
    enabled_service_principals: NotRequired[
        "capo_organizations.types.enabled_service_principals.EnabledServicePrincipals"
    ]
    """<p>A list of the service principals for the services that are enabled to integrate with your organization. Each principal is a structure that includes the name and the date that it was enabled for integration with Organizations.</p>"""
    next_token: NotRequired["capo_organizations.types.next_token.NextToken"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListAWSServiceAccessForOrganizationResponse:
    out: ListAWSServiceAccessForOrganizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("EnabledServicePrincipals") is not None:
        import capo_organizations.types.enabled_service_principals

        out["enabled_service_principals"] = (
            capo_organizations.types.enabled_service_principals._deserialize_aws_json_1_1(
                data["EnabledServicePrincipals"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
