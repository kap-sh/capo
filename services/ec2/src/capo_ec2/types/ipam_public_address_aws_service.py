"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPublicAddressAwsService``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPublicAddressAwsService: TypeAlias = Literal[
    "nat-gateway",
    "database-migration-service",
    "redshift",
    "elastic-container-service",
    "relational-database-service",
    "site-to-site-vpn",
    "load-balancer",
    "global-accelerator",
    "cloudfront",
    "other",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamPublicAddressAwsService:
    return cast(IpamPublicAddressAwsService, text)


def _deserialize_ec2_query(el: Element) -> IpamPublicAddressAwsService:
    return _from_ec2_query_text(el.text or "")
