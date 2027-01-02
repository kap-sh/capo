"""Generated from Smithy shape ``com.amazonaws.securityagent#IntegratedResourceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.integrated_resource_metadata
    import capo_securityagent.types.integration_id
    import capo_securityagent.types.provider_resource_capabilities


class IntegratedResourceSummary(TypedDict, closed=True):
    integration_id: "capo_securityagent.types.integration_id.IntegrationId"
    """<p>The unique identifier of the integration that provides access to the resource.</p>"""
    resource: "capo_securityagent.types.integrated_resource_metadata.IntegratedResourceMetadata"
    """<p>The metadata for the integrated resource.</p>"""
    capabilities: NotRequired[
        "capo_securityagent.types.provider_resource_capabilities.ProviderResourceCapabilities"
    ]
    """<p>The capabilities enabled for the integrated resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IntegratedResourceSummary:
    out: IntegratedResourceSummary = {}  # type: ignore[typeddict-item]
    if data.get("integrationId") is not None:
        out["integration_id"] = data["integrationId"]
    else:
        out["integration_id"] = ""
    if data.get("resource") is not None:
        import capo_securityagent.types.integrated_resource_metadata

        out["resource"] = (
            capo_securityagent.types.integrated_resource_metadata._deserialize_json(
                data["resource"]
            )
        )
    else:
        out["resource"] = {"$unknown": {"name": ""}}
    if data.get("capabilities") is not None:
        import capo_securityagent.types.provider_resource_capabilities

        out["capabilities"] = (
            capo_securityagent.types.provider_resource_capabilities._deserialize_json(
                data["capabilities"]
            )
        )
    return out
