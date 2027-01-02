"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateNetworkResourceMetadataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_resource_metadata_map
    import capo_networkmanager.types.resource_arn


class UpdateNetworkResourceMetadataResponse(TypedDict, closed=True):
    resource_arn: NotRequired["capo_networkmanager.types.resource_arn.ResourceArn"]
    """<p>The ARN of the resource.</p>"""
    metadata: NotRequired[
        "capo_networkmanager.types.network_resource_metadata_map.NetworkResourceMetadataMap"
    ]
    """<p>The updated resource metadata.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateNetworkResourceMetadataResponse:
    out: UpdateNetworkResourceMetadataResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Metadata") is not None:
        import capo_networkmanager.types.network_resource_metadata_map

        out["metadata"] = (
            capo_networkmanager.types.network_resource_metadata_map._deserialize_json(
                data["Metadata"]
            )
        )
    return out
