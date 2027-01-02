"""Generated from Smithy shape ``com.amazonaws.ses#MailFromDomainAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.identity
    import capo_ses.types.identity_mail_from_domain_attributes

MailFromDomainAttributes: TypeAlias = dict[
    "capo_ses.types.identity.Identity",
    "capo_ses.types.identity_mail_from_domain_attributes.IdentityMailFromDomainAttributes",
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> MailFromDomainAttributes:
    out: MailFromDomainAttributes = {}
    for entry in el.findall("entry"):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        import capo_ses.types.identity_mail_from_domain_attributes

        value = capo_ses.types.identity_mail_from_domain_attributes._deserialize_query(
            value_element
        )
        out[key] = value
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> MailFromDomainAttributes:
    out: MailFromDomainAttributes = {}
    for entry in parent.findall(tag):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        import capo_ses.types.identity_mail_from_domain_attributes

        value = capo_ses.types.identity_mail_from_domain_attributes._deserialize_query(
            value_element
        )
        out[key] = value
    return out
