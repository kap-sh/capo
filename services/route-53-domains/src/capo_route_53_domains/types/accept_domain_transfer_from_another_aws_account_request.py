"""Generated from Smithy shape ``com.amazonaws.route53domains#AcceptDomainTransferFromAnotherAwsAccountRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.domain_name
    import capo_route_53_domains.types.password


class AcceptDomainTransferFromAnotherAwsAccountRequest(TypedDict, closed=True):
    domain_name: "capo_route_53_domains.types.domain_name.DomainName"
    """<p>The name of the domain that was specified when another Amazon Web Services account submitted a <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_TransferDomainToAnotherAwsAccount.html">TransferDomainToAnotherAwsAccount</a> request. </p>"""
    password: "capo_route_53_domains.types.password.Password"
    """<p>The password that was returned by the <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_TransferDomainToAnotherAwsAccount.html">TransferDomainToAnotherAwsAccount</a> request. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: AcceptDomainTransferFromAnotherAwsAccountRequest,
) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    out["Password"] = value["password"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AcceptDomainTransferFromAnotherAwsAccountRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    out["Password"] = value["password"]
    return out


def _redact_sensitive(
    value: AcceptDomainTransferFromAnotherAwsAccountRequest,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "password" in value:
        out["password"] = "*** Sensitive Data Redacted ***"
    return out
