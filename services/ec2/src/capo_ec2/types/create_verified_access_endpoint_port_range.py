"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVerifiedAccessEndpointPortRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.verified_access_endpoint_port_number


class CreateVerifiedAccessEndpointPortRange(TypedDict, closed=True):
    from_port: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_number.VerifiedAccessEndpointPortNumber"
    ]
    """<p>The start of the port range.</p>"""
    to_port: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_number.VerifiedAccessEndpointPortNumber"
    ]
    """<p>The end of the port range.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVerifiedAccessEndpointPortRange,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "from_port" in value:
        pairs.append((f"{key_prefix}FromPort", str(value["from_port"])))
    if "to_port" in value:
        pairs.append((f"{key_prefix}ToPort", str(value["to_port"])))
