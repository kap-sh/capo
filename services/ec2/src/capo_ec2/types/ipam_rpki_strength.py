"""Generated from Smithy shape ``com.amazonaws.ec2#IpamRpkiStrength``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

"""<p>The RPKI enforcement strength for route protection.</p>"""
IpamRpkiStrength: TypeAlias = Literal[
    "strict",
    "permissive",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamRpkiStrength:
    return cast(IpamRpkiStrength, text)


def _deserialize_ec2_query(el: Element) -> IpamRpkiStrength:
    return _from_ec2_query_text(el.text or "")
