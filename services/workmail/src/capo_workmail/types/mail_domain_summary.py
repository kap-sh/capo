"""Generated from Smithy shape ``com.amazonaws.workmail#MailDomainSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.boolean
    import capo_workmail.types.domain_name


class MailDomainSummary(TypedDict, closed=True):
    domain_name: NotRequired["capo_workmail.types.domain_name.DomainName"]
    """<p>The domain name.</p>"""
    default_domain: "capo_workmail.types.boolean.Boolean"
    """<p>Whether the domain is default or not.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MailDomainSummary:
    out: MailDomainSummary = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("DefaultDomain") is not None:
        out["default_domain"] = data["DefaultDomain"]
    else:
        out["default_domain"] = False
    return out
