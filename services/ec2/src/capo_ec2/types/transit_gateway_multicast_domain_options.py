"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMulticastDomainOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.auto_accept_shared_associations_value
    import capo_ec2.types.igmpv2_support_value
    import capo_ec2.types.static_sources_support_value


class TransitGatewayMulticastDomainOptions(TypedDict, closed=True):
    igmpv2_support: NotRequired[
        "capo_ec2.types.igmpv2_support_value.Igmpv2SupportValue"
    ]
    """<p>Indicates whether Internet Group Management Protocol (IGMP) version 2 is turned on for the transit gateway multicast domain.</p>"""
    static_sources_support: NotRequired[
        "capo_ec2.types.static_sources_support_value.StaticSourcesSupportValue"
    ]
    """<p>Indicates whether support for statically configuring transit gateway multicast group sources is turned on.</p>"""
    auto_accept_shared_associations: NotRequired[
        "capo_ec2.types.auto_accept_shared_associations_value.AutoAcceptSharedAssociationsValue"
    ]
    """<p>Indicates whether to automatically cross-account subnet associations that are associated with the transit gateway multicast domain.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayMulticastDomainOptions:
    out: TransitGatewayMulticastDomainOptions = {}  # type: ignore[typeddict-item]
    child_igmpv2_support = el.find("igmpv2Support")
    if child_igmpv2_support is not None:
        import capo_ec2.types.igmpv2_support_value

        out["igmpv2_support"] = (
            capo_ec2.types.igmpv2_support_value._deserialize_ec2_query(
                child_igmpv2_support
            )
        )
    child_static_sources_support = el.find("staticSourcesSupport")
    if child_static_sources_support is not None:
        import capo_ec2.types.static_sources_support_value

        out["static_sources_support"] = (
            capo_ec2.types.static_sources_support_value._deserialize_ec2_query(
                child_static_sources_support
            )
        )
    child_auto_accept_shared_associations = el.find("autoAcceptSharedAssociations")
    if child_auto_accept_shared_associations is not None:
        import capo_ec2.types.auto_accept_shared_associations_value

        out["auto_accept_shared_associations"] = (
            capo_ec2.types.auto_accept_shared_associations_value._deserialize_ec2_query(
                child_auto_accept_shared_associations
            )
        )
    return out
