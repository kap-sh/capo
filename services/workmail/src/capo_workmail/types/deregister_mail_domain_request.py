"""Generated from Smithy shape ``com.amazonaws.workmail#DeregisterMailDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.organization_id
    import capo_workmail.types.work_mail_domain_name


class DeregisterMailDomainRequest(TypedDict, closed=True):
    organization_id: "capo_workmail.types.organization_id.OrganizationId"
    """<p>The WorkMail organization for which the domain will be deregistered.</p>"""
    domain_name: "capo_workmail.types.work_mail_domain_name.WorkMailDomainName"
    """<p>The domain to deregister in WorkMail and SES.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeregisterMailDomainRequest) -> dict:
    out: dict = {}
    out["OrganizationId"] = value["organization_id"]
    out["DomainName"] = value["domain_name"]
    return out
