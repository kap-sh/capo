"""Generated from Smithy shape ``com.amazonaws.cloudformation#RegistrationTokenList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.registration_token

RegistrationTokenList: TypeAlias = list[
    "capo_cloudformation.types.registration_token.RegistrationToken"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RegistrationTokenList:
    out: RegistrationTokenList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> RegistrationTokenList:
    out: RegistrationTokenList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
