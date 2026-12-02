"""Generated from Smithy shape ``com.amazonaws.apiportal#ApiInventoryFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_source
    import capo_apiportal.types.resource_arn


class ApiInventoryFilters(TypedDict, closed=True):
    discovery_source: NotRequired[
        "capo_apiportal.types.discovery_source.DiscoverySource"
    ]
    resource_arn: NotRequired["capo_apiportal.types.resource_arn.ResourceArn"]
    """Return only APIs served by this resource."""


# --- restJson1 ser/de ---
def serialize_json(value: ApiInventoryFilters) -> dict:
    out: dict = {}
    if "discovery_source" in value:
        import capo_apiportal.types.discovery_source

        out["discoverySource"] = capo_apiportal.types.discovery_source.serialize_json(
            value["discovery_source"]
        )
    if "resource_arn" in value:
        out["resourceArn"] = value["resource_arn"]
    return out


def deserialize_json(data: dict) -> ApiInventoryFilters:
    out: ApiInventoryFilters = {}  # type: ignore[typeddict-item]
    if data.get("discoverySource") is not None:
        import capo_apiportal.types.discovery_source

        out["discovery_source"] = (
            capo_apiportal.types.discovery_source.deserialize_json(
                data["discoverySource"]
            )
        )
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    return out
