"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#ConversationLogsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.iam_role_arn
    import capo_lex_model_building_service.types.log_settings_response_list


class ConversationLogsResponse(TypedDict, closed=True):
    log_settings: NotRequired[
        "capo_lex_model_building_service.types.log_settings_response_list.LogSettingsResponseList"
    ]
    """<p>The settings for your conversation logs. You can log text, audio, or both.</p>"""
    iam_role_arn: NotRequired[
        "capo_lex_model_building_service.types.iam_role_arn.IamRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM role used to write your logs to CloudWatch Logs or an S3 bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConversationLogsResponse:
    out: ConversationLogsResponse = {}  # type: ignore[typeddict-item]
    if data.get("logSettings") is not None:
        import capo_lex_model_building_service.types.log_settings_response_list

        out["log_settings"] = (
            capo_lex_model_building_service.types.log_settings_response_list._deserialize_json(
                data["logSettings"]
            )
        )
    if data.get("iamRoleArn") is not None:
        out["iam_role_arn"] = data["iamRoleArn"]
    return out
