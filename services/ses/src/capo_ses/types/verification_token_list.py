"""Generated from Smithy shape ``com.amazonaws.ses#VerificationTokenList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.verification_token

VerificationTokenList: TypeAlias = list[
    "capo_ses.types.verification_token.VerificationToken"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> VerificationTokenList:
    out: VerificationTokenList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> VerificationTokenList:
    out: VerificationTokenList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
