"""Generated from Smithy shape ``com.amazonaws.organizations#DelegatedService``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.service_principal
    import capo_organizations.types.timestamp


class DelegatedService(TypedDict, closed=True):
    service_principal: NotRequired[
        "capo_organizations.types.service_principal.ServicePrincipal"
    ]
    """<p>The name of an Amazon Web Services service that can request an operation for the specified service. This is typically in the form of a URL, such as: <code> <i>servicename</i>.amazonaws.com</code>.</p>"""
    delegation_enabled_date: NotRequired["capo_organizations.types.timestamp.Timestamp"]
    """<p>The date that the account became a delegated administrator for this service. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DelegatedService:
    out: DelegatedService = {}  # type: ignore[typeddict-item]
    if data.get("ServicePrincipal") is not None:
        out["service_principal"] = data["ServicePrincipal"]
    if data.get("DelegationEnabledDate") is not None:
        import capo_organizations.types.timestamp

        out["delegation_enabled_date"] = (
            capo_organizations.types.timestamp._deserialize_aws_json_1_1(
                data["DelegationEnabledDate"]
            )
        )
    return out
