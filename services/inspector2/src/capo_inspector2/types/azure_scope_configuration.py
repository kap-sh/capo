"""Generated from Smithy shape ``com.amazonaws.inspector2#AzureScopeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.scope_configuration


class AzureScopeConfiguration(TypedDict, closed=True):
    vm_scanning: NotRequired[
        "capo_inspector2.types.scope_configuration.ScopeConfiguration"
    ]
    """<p>The scope configuration for VM scanning.</p>"""
    container_image_scanning: NotRequired[
        "capo_inspector2.types.scope_configuration.ScopeConfiguration"
    ]
    """<p>The scope configuration for container image scanning.</p>"""
    serverless_scanning: NotRequired[
        "capo_inspector2.types.scope_configuration.ScopeConfiguration"
    ]
    """<p>The scope configuration for serverless scanning.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AzureScopeConfiguration:
    out: AzureScopeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("vmScanning") is not None:
        import capo_inspector2.types.scope_configuration

        out["vm_scanning"] = (
            capo_inspector2.types.scope_configuration._deserialize_json(
                data["vmScanning"]
            )
        )
    if data.get("containerImageScanning") is not None:
        import capo_inspector2.types.scope_configuration

        out["container_image_scanning"] = (
            capo_inspector2.types.scope_configuration._deserialize_json(
                data["containerImageScanning"]
            )
        )
    if data.get("serverlessScanning") is not None:
        import capo_inspector2.types.scope_configuration

        out["serverless_scanning"] = (
            capo_inspector2.types.scope_configuration._deserialize_json(
                data["serverlessScanning"]
            )
        )
    return out
