"""Generated from Smithy shape ``com.amazonaws.sts#transactionContextIdentityProviderMapType``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.transaction_context_key_type
    import capo_sts.types.transaction_context_value_type

transactionContextIdentityProviderMapType: TypeAlias = dict[
    "capo_sts.types.transaction_context_key_type.transactionContextKeyType",
    "capo_sts.types.transaction_context_value_type.transactionContextValueType",
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> transactionContextIdentityProviderMapType:
    out: transactionContextIdentityProviderMapType = {}
    for entry in el.findall("entry"):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        value = str(value_element.text or "")
        out[key] = value
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> transactionContextIdentityProviderMapType:
    out: transactionContextIdentityProviderMapType = {}
    for entry in parent.findall(tag):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        value = str(value_element.text or "")
        out[key] = value
    return out


def _redact_sensitive(
    value: transactionContextIdentityProviderMapType,
) -> dict[str, Any]:
    return dict.fromkeys(value, "*** Sensitive Data Redacted ***")
