"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRdsDbDomainMembership``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsRdsDbDomainMembership(TypedDict, closed=True):
    domain: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The identifier of the Active Directory domain.</p>"""
    status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The status of the Active Directory Domain membership for the DB instance.</p>"""
    fqdn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The fully qualified domain name of the Active Directory domain.</p>"""
    iam_role_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the IAM role to use when making API calls to the Directory Service.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRdsDbDomainMembership) -> dict:
    out: dict = {}
    if "domain" in value:
        out["Domain"] = value["domain"]
    if "status" in value:
        out["Status"] = value["status"]
    if "fqdn" in value:
        out["Fqdn"] = value["fqdn"]
    if "iam_role_name" in value:
        out["IamRoleName"] = value["iam_role_name"]
    return out


def _deserialize_json(data: dict) -> AwsRdsDbDomainMembership:
    out: AwsRdsDbDomainMembership = {}  # type: ignore[typeddict-item]
    if data.get("Domain") is not None:
        out["domain"] = data["Domain"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("Fqdn") is not None:
        out["fqdn"] = data["Fqdn"]
    if data.get("IamRoleName") is not None:
        out["iam_role_name"] = data["IamRoleName"]
    return out
