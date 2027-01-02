"""Generated from Smithy shape ``com.amazonaws.ecr#PutSigningConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.signing_configuration


class PutSigningConfigurationRequest(TypedDict, closed=True):
    signing_configuration: "capo_ecr.types.signing_configuration.SigningConfiguration"
    """<p>The signing configuration to assign to the registry.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutSigningConfigurationRequest) -> dict:
    out: dict = {}
    import capo_ecr.types.signing_configuration

    out["signingConfiguration"] = (
        capo_ecr.types.signing_configuration._serialize_aws_json_1_1(
            value["signing_configuration"]
        )
    )
    return out
