"""Generated from Smithy shape ``com.amazonaws.ec2#CreateTransitGatewayMulticastDomainRequestOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.auto_accept_shared_associations_value
    import capo_ec2.types.igmpv2_support_value
    import capo_ec2.types.static_sources_support_value


class CreateTransitGatewayMulticastDomainRequestOptions(TypedDict, closed=True):
    igmpv2_support: NotRequired[
        "capo_ec2.types.igmpv2_support_value.Igmpv2SupportValue"
    ]
    """<p>Specify whether to enable Internet Group Management Protocol (IGMP) version 2 for the transit gateway multicast domain.</p>"""
    static_sources_support: NotRequired[
        "capo_ec2.types.static_sources_support_value.StaticSourcesSupportValue"
    ]
    """<p>Specify whether to enable support for statically configuring multicast group sources for a domain.</p>"""
    auto_accept_shared_associations: NotRequired[
        "capo_ec2.types.auto_accept_shared_associations_value.AutoAcceptSharedAssociationsValue"
    ]
    """<p>Indicates whether to automatically accept cross-account subnet associations that are associated with the transit gateway multicast domain.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateTransitGatewayMulticastDomainRequestOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "igmpv2_support" in value:
        import capo_ec2.types.igmpv2_support_value

        capo_ec2.types.igmpv2_support_value._serialize_ec2_query(
            value["igmpv2_support"], pairs, f"{key_prefix}Igmpv2Support"
        )
    if "static_sources_support" in value:
        import capo_ec2.types.static_sources_support_value

        capo_ec2.types.static_sources_support_value._serialize_ec2_query(
            value["static_sources_support"], pairs, f"{key_prefix}StaticSourcesSupport"
        )
    if "auto_accept_shared_associations" in value:
        import capo_ec2.types.auto_accept_shared_associations_value

        capo_ec2.types.auto_accept_shared_associations_value._serialize_ec2_query(
            value["auto_accept_shared_associations"],
            pairs,
            f"{key_prefix}AutoAcceptSharedAssociations",
        )
