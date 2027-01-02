"""Generated from Smithy shape ``com.amazonaws.ec2#EnaSrdSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.ena_srd_udp_specification


class EnaSrdSpecification(TypedDict, closed=True):
    ena_srd_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether ENA Express is enabled for the network interface.</p>"""
    ena_srd_udp_specification: NotRequired[
        "capo_ec2.types.ena_srd_udp_specification.EnaSrdUdpSpecification"
    ]
    """<p>Configures ENA Express for UDP network traffic.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: EnaSrdSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "ena_srd_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}EnaSrdEnabled",
                "true" if value["ena_srd_enabled"] else "false",
            )
        )
    if "ena_srd_udp_specification" in value:
        import capo_ec2.types.ena_srd_udp_specification

        capo_ec2.types.ena_srd_udp_specification._serialize_ec2_query(
            value["ena_srd_udp_specification"],
            pairs,
            f"{key_prefix}EnaSrdUdpSpecification",
        )
