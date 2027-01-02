"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeBotResourceGenerationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bedrock_model_arn
    import capo_lex_models_v2.types.bot_version
    import capo_lex_models_v2.types.failure_reasons
    import capo_lex_models_v2.types.generation_input
    import capo_lex_models_v2.types.generation_status
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.locale_id
    import capo_lex_models_v2.types.presigned_s3_url
    import capo_lex_models_v2.types.timestamp


class DescribeBotResourceGenerationResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the bot for which the generation request was made.</p>"""
    bot_version: NotRequired["capo_lex_models_v2.types.bot_version.BotVersion"]
    """<p>The version of the bot for which the generation request was made.</p>"""
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The locale of the bot for which the generation request was made.</p>"""
    generation_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The generation ID for which to return the generation details.</p>"""
    failure_reasons: NotRequired[
        "capo_lex_models_v2.types.failure_reasons.FailureReasons"
    ]
    """<p>A list of reasons why the generation of bot resources through natural language description failed.</p>"""
    generation_status: NotRequired[
        "capo_lex_models_v2.types.generation_status.GenerationStatus"
    ]
    """<p>The status of the generation request.</p>"""
    generation_input_prompt: NotRequired[
        "capo_lex_models_v2.types.generation_input.GenerationInput"
    ]
    """<p>The prompt used in the generation request.</p>"""
    generated_bot_locale_url: NotRequired[
        "capo_lex_models_v2.types.presigned_s3_url.PresignedS3Url"
    ]
    """<p>The Amazon S3 location of the generated bot locale configuration.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time at which the item was generated.</p>"""
    model_arn: NotRequired["capo_lex_models_v2.types.bedrock_model_arn.BedrockModelArn"]
    """<p>The ARN of the model used to generate the bot resources.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time at which the generated item was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeBotResourceGenerationResponse:
    out: DescribeBotResourceGenerationResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    if data.get("generationId") is not None:
        out["generation_id"] = data["generationId"]
    if data.get("failureReasons") is not None:
        import capo_lex_models_v2.types.failure_reasons

        out["failure_reasons"] = (
            capo_lex_models_v2.types.failure_reasons._deserialize_json(
                data["failureReasons"]
            )
        )
    if data.get("generationStatus") is not None:
        import capo_lex_models_v2.types.generation_status

        out["generation_status"] = (
            capo_lex_models_v2.types.generation_status._deserialize_json(
                data["generationStatus"]
            )
        )
    if data.get("generationInputPrompt") is not None:
        out["generation_input_prompt"] = data["generationInputPrompt"]
    if data.get("generatedBotLocaleUrl") is not None:
        out["generated_bot_locale_url"] = data["generatedBotLocaleUrl"]
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("modelArn") is not None:
        out["model_arn"] = data["modelArn"]
    if data.get("lastUpdatedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDateTime"]
            )
        )
    return out
