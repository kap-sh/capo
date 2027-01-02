"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#DisassociateAwsTrainingCertificationEmailDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.client_token
    import capo_partnercentral_account.types.domain_name
    import capo_partnercentral_account.types.partner_identifier


class DisassociateAwsTrainingCertificationEmailDomainRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog identifier for the partner account.</p>"""
    identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier"
    """<p>The unique identifier of the partner account.</p>"""
    client_token: NotRequired[
        "capo_partnercentral_account.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    domain_name: "capo_partnercentral_account.types.domain_name.DomainName"
    """<p>The domain name to disassociate from AWS training and certification.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: DisassociateAwsTrainingCertificationEmailDomainRequest,
) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["Identifier"] = value["identifier"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["DomainName"] = value["domain_name"]
    return out
