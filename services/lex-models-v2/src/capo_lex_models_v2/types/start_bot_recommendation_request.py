"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#StartBotRecommendationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_lex_models_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lex_models_v2.types.draft_bot_version
    import capo_lex_models_v2.types.encryption_setting
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.locale_id
    import capo_lex_models_v2.types.transcript_source_setting


class StartBotRecommendationRequest(TypedDict, closed=True):
    bot_id: "capo_lex_models_v2.types.id.Id"
    """<p>The unique identifier of the bot containing the bot recommendation.</p>"""
    bot_version: "capo_lex_models_v2.types.draft_bot_version.DraftBotVersion"
    """<p>The version of the bot containing the bot recommendation.</p>"""
    locale_id: "capo_lex_models_v2.types.locale_id.LocaleId"
    """<p>The identifier of the language and locale of the bot recommendation to start. The string must match one of the supported locales. For more information, see <a href="https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html">Supported languages</a> </p>"""
    transcript_source_setting: (
        "capo_lex_models_v2.types.transcript_source_setting.TranscriptSourceSetting"
    )
    """<p>The object representing the Amazon S3 bucket containing the transcript, as well as the associated metadata.</p>"""
    encryption_setting: NotRequired[
        "capo_lex_models_v2.types.encryption_setting.EncryptionSetting"
    ]
    """<p>The object representing the passwords that will be used to encrypt the data related to the bot recommendation results, as well as the KMS key ARN used to encrypt the associated metadata.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartBotRecommendationRequest) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.transcript_source_setting

    out["transcriptSourceSetting"] = (
        capo_lex_models_v2.types.transcript_source_setting.serialize_json(
            value["transcript_source_setting"]
        )
    )
    if "encryption_setting" in value:
        import capo_lex_models_v2.types.encryption_setting

        out["encryptionSetting"] = (
            capo_lex_models_v2.types.encryption_setting.serialize_json(
                value["encryption_setting"]
            )
        )
    return out


def deserialize_json(data: dict) -> StartBotRecommendationRequest:
    out: StartBotRecommendationRequest = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    else:
        out["bot_id"] = ""
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    else:
        out["bot_version"] = ""
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    else:
        out["locale_id"] = ""
    if data.get("transcriptSourceSetting") is not None:
        import capo_lex_models_v2.types.transcript_source_setting

        out["transcript_source_setting"] = (
            capo_lex_models_v2.types.transcript_source_setting.deserialize_json(
                data["transcriptSourceSetting"]
            )
        )
    else:
        raise DeserializationError(
            "StartBotRecommendationRequest.transcript_source_setting required"
        )
    if data.get("encryptionSetting") is not None:
        import capo_lex_models_v2.types.encryption_setting

        out["encryption_setting"] = (
            capo_lex_models_v2.types.encryption_setting.deserialize_json(
                data["encryptionSetting"]
            )
        )
    return out


def redact_sensitive(value: StartBotRecommendationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "encryption_setting" in value:
        import capo_lex_models_v2.types.encryption_setting

        out["encryption_setting"] = (
            capo_lex_models_v2.types.encryption_setting.redact_sensitive(
                value["encryption_setting"]
            )
        )
    return out
