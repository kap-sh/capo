"""Generated from Smithy shape ``com.amazonaws.securityagent#IntegratedResourceInputItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.integrated_resource
    import capo_securityagent.types.provider_resource_capabilities


class IntegratedResourceInputItem(TypedDict, closed=True):
    resource: "capo_securityagent.types.integrated_resource.IntegratedResource"
    """<p>The integrated resource to update.</p>"""
    capabilities: NotRequired[
        "capo_securityagent.types.provider_resource_capabilities.ProviderResourceCapabilities"
    ]
    """<p>The capabilities to enable for the integrated resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IntegratedResourceInputItem) -> dict:
    out: dict = {}
    import capo_securityagent.types.integrated_resource

    out["resource"] = capo_securityagent.types.integrated_resource._serialize_json(
        value["resource"]
    )
    if "capabilities" in value:
        import capo_securityagent.types.provider_resource_capabilities

        out["capabilities"] = (
            capo_securityagent.types.provider_resource_capabilities._serialize_json(
                value["capabilities"]
            )
        )
    return out
