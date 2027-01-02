"""Generated from Smithy shape ``com.amazonaws.route53domains#RejectDomainTransferFromAnotherAwsAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.domain_name


class RejectDomainTransferFromAnotherAwsAccountRequest(TypedDict, closed=True):
    domain_name: "capo_route_53_domains.types.domain_name.DomainName"
    """<p>The name of the domain that was specified when another Amazon Web Services account submitted a <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_TransferDomainToAnotherAwsAccount.html">TransferDomainToAnotherAwsAccount</a> request. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: RejectDomainTransferFromAnotherAwsAccountRequest,
) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RejectDomainTransferFromAnotherAwsAccountRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    return out
