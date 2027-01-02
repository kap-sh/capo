"""Generated from Smithy shape ``com.amazonaws.ec2#IpamRpkiStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

"""<p>The RPKI validation status of a BGP route.</p>"""
IpamRpkiStatus: TypeAlias = Literal[
    "valid",
    "invalid",
    "unknown",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamRpkiStatus:
    return cast(IpamRpkiStatus, text)


def _deserialize_ec2_query(el: Element) -> IpamRpkiStatus:
    return _from_ec2_query_text(el.text or "")
