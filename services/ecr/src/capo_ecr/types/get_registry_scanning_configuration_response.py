"""Generated from Smithy shape ``com.amazonaws.ecr#GetRegistryScanningConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.registry_id
    import capo_ecr.types.registry_scanning_configuration


class GetRegistryScanningConfigurationResponse(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The registry ID associated with the request.</p>"""
    scanning_configuration: NotRequired[
        "capo_ecr.types.registry_scanning_configuration.RegistryScanningConfiguration"
    ]
    """<p>The scanning configuration for the registry.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRegistryScanningConfigurationResponse:
    out: GetRegistryScanningConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("scanningConfiguration") is not None:
        import capo_ecr.types.registry_scanning_configuration

        out["scanning_configuration"] = (
            capo_ecr.types.registry_scanning_configuration._deserialize_aws_json_1_1(
                data["scanningConfiguration"]
            )
        )
    return out
