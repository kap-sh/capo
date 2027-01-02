"""Generated from Smithy shape ``com.amazonaws.workmail#MailDomains``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.mail_domain_summary

MailDomains: TypeAlias = list[
    "capo_workmail.types.mail_domain_summary.MailDomainSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MailDomains:
    import capo_workmail.types.mail_domain_summary

    out: MailDomains = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.mail_domain_summary._deserialize_aws_json_1_1(item)
        )
    return out
