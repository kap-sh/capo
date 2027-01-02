"""Generated from Smithy shape ``com.amazonaws.ec2#SpotInstanceRequestList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.spot_instance_request

SpotInstanceRequestList: TypeAlias = list[
    "capo_ec2.types.spot_instance_request.SpotInstanceRequest"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SpotInstanceRequestList:
    import capo_ec2.types.spot_instance_request

    out: SpotInstanceRequestList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.spot_instance_request._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> SpotInstanceRequestList:
    import capo_ec2.types.spot_instance_request

    out: SpotInstanceRequestList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.spot_instance_request._deserialize_ec2_query(child))
    return out


def _redact_sensitive(value: SpotInstanceRequestList) -> list[Any]:
    import capo_ec2.types.spot_instance_request

    return [
        capo_ec2.types.spot_instance_request._redact_sensitive(item) for item in value
    ]
