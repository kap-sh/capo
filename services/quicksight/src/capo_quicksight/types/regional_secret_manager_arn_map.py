"""Generated from Smithy shape ``com.amazonaws.quicksight#RegionalSecretManagerArnMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.access_control_application_secret_manager_arn
    import capo_quicksight.types.aws_region

RegionalSecretManagerArnMap: TypeAlias = dict[
    "capo_quicksight.types.aws_region.AwsRegion",
    "capo_quicksight.types.access_control_application_secret_manager_arn.AccessControlApplicationSecretManagerArn",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: RegionalSecretManagerArnMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> RegionalSecretManagerArnMap:
    out: RegionalSecretManagerArnMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
