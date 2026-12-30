"""Generated from Smithy shape ``com.amazonaws.redshift#AuthenticationProfileList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.authentication_profile

AuthenticationProfileList: TypeAlias = list[
    "capo_redshift.types.authentication_profile.AuthenticationProfile"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> AuthenticationProfileList:
    import capo_redshift.types.authentication_profile

    out: AuthenticationProfileList = []
    for child in el.findall("member"):
        out.append(capo_redshift.types.authentication_profile.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> AuthenticationProfileList:
    import capo_redshift.types.authentication_profile

    out: AuthenticationProfileList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.authentication_profile.deserialize_query(child))
    return out
