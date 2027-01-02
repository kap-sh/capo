"""Generated from Smithy shape ``com.amazonaws.configservice#AssociateResourceTypesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_config_service.errors import DeserializationError

if TYPE_CHECKING:
    import capo_config_service.types.configuration_recorder


class AssociateResourceTypesResponse(TypedDict, closed=True):
    configuration_recorder: (
        "capo_config_service.types.configuration_recorder.ConfigurationRecorder"
    )


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociateResourceTypesResponse:
    out: AssociateResourceTypesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationRecorder") is not None:
        import capo_config_service.types.configuration_recorder

        out["configuration_recorder"] = (
            capo_config_service.types.configuration_recorder._deserialize_aws_json_1_1(
                data["ConfigurationRecorder"]
            )
        )
    else:
        raise DeserializationError(
            "AssociateResourceTypesResponse.configuration_recorder required"
        )
    return out
