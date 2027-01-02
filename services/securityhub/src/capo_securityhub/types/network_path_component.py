"""Generated from Smithy shape ``com.amazonaws.securityhub#NetworkPathComponent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.network_header
    import capo_securityhub.types.non_empty_string


class NetworkPathComponent(TypedDict, closed=True):
    component_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The identifier of a component in the network path.</p> <p>Length Constraints: Minimum of 1. Maximum of 32.</p>"""
    component_type: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The type of component.</p> <p>Length Constraints: Minimum of 1. Maximum of 32.</p>"""
    egress: NotRequired["capo_securityhub.types.network_header.NetworkHeader"]
    """<p>Information about the component that comes after the current component in the network path.</p>"""
    ingress: NotRequired["capo_securityhub.types.network_header.NetworkHeader"]
    """<p>Information about the component that comes before the current node in the network path.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkPathComponent) -> dict:
    out: dict = {}
    if "component_id" in value:
        out["ComponentId"] = value["component_id"]
    if "component_type" in value:
        out["ComponentType"] = value["component_type"]
    if "egress" in value:
        import capo_securityhub.types.network_header

        out["Egress"] = capo_securityhub.types.network_header._serialize_json(
            value["egress"]
        )
    if "ingress" in value:
        import capo_securityhub.types.network_header

        out["Ingress"] = capo_securityhub.types.network_header._serialize_json(
            value["ingress"]
        )
    return out


def _deserialize_json(data: dict) -> NetworkPathComponent:
    out: NetworkPathComponent = {}  # type: ignore[typeddict-item]
    if data.get("ComponentId") is not None:
        out["component_id"] = data["ComponentId"]
    if data.get("ComponentType") is not None:
        out["component_type"] = data["ComponentType"]
    if data.get("Egress") is not None:
        import capo_securityhub.types.network_header

        out["egress"] = capo_securityhub.types.network_header._deserialize_json(
            data["Egress"]
        )
    if data.get("Ingress") is not None:
        import capo_securityhub.types.network_header

        out["ingress"] = capo_securityhub.types.network_header._deserialize_json(
            data["Ingress"]
        )
    return out
