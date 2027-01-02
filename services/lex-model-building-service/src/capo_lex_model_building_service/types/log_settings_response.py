"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#LogSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.destination
    import capo_lex_model_building_service.types.kms_key_arn
    import capo_lex_model_building_service.types.log_type
    import capo_lex_model_building_service.types.resource_arn
    import capo_lex_model_building_service.types.resource_prefix


class LogSettingsResponse(TypedDict, closed=True):
    log_type: NotRequired["capo_lex_model_building_service.types.log_type.LogType"]
    """<p>The type of logging that is enabled.</p>"""
    destination: NotRequired[
        "capo_lex_model_building_service.types.destination.Destination"
    ]
    """<p>The destination where logs are delivered.</p>"""
    kms_key_arn: NotRequired[
        "capo_lex_model_building_service.types.kms_key_arn.KmsKeyArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the key used to encrypt audio logs in an S3 bucket.</p>"""
    resource_arn: NotRequired[
        "capo_lex_model_building_service.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the CloudWatch Logs log group or S3 bucket where the logs are delivered.</p>"""
    resource_prefix: NotRequired[
        "capo_lex_model_building_service.types.resource_prefix.ResourcePrefix"
    ]
    """<p>The resource prefix is the first part of the S3 object key within the S3 bucket that you specified to contain audio logs. For CloudWatch Logs it is the prefix of the log stream name within the log group that you specified. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogSettingsResponse:
    out: LogSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("logType") is not None:
        import capo_lex_model_building_service.types.log_type

        out["log_type"] = (
            capo_lex_model_building_service.types.log_type._deserialize_json(
                data["logType"]
            )
        )
    if data.get("destination") is not None:
        import capo_lex_model_building_service.types.destination

        out["destination"] = (
            capo_lex_model_building_service.types.destination._deserialize_json(
                data["destination"]
            )
        )
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("resourcePrefix") is not None:
        out["resource_prefix"] = data["resourcePrefix"]
    return out
