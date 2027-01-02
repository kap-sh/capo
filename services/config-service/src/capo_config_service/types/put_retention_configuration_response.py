"""Generated from Smithy shape ``com.amazonaws.configservice#PutRetentionConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.retention_configuration


class PutRetentionConfigurationResponse(TypedDict, closed=True):
    retention_configuration: NotRequired[
        "capo_config_service.types.retention_configuration.RetentionConfiguration"
    ]
    """<p>Returns a retention configuration object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutRetentionConfigurationResponse:
    out: PutRetentionConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("RetentionConfiguration") is not None:
        import capo_config_service.types.retention_configuration

        out["retention_configuration"] = (
            capo_config_service.types.retention_configuration._deserialize_aws_json_1_1(
                data["RetentionConfiguration"]
            )
        )
    return out
