"""Generated from Smithy shape ``com.amazonaws.ecr#PutRegistryScanningConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.registry_scanning_configuration


class PutRegistryScanningConfigurationResponse(TypedDict, closed=True):
    registry_scanning_configuration: NotRequired[
        "capo_ecr.types.registry_scanning_configuration.RegistryScanningConfiguration"
    ]
    """<p>The scanning configuration for your registry.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutRegistryScanningConfigurationResponse:
    out: PutRegistryScanningConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryScanningConfiguration") is not None:
        import capo_ecr.types.registry_scanning_configuration

        out["registry_scanning_configuration"] = (
            capo_ecr.types.registry_scanning_configuration._deserialize_aws_json_1_1(
                data["registryScanningConfiguration"]
            )
        )
    return out
