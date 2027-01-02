"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotRecommendationResults``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_recommendation_result_statistics
    import capo_lex_models_v2.types.presigned_s3_url


class BotRecommendationResults(TypedDict, closed=True):
    bot_locale_export_url: NotRequired[
        "capo_lex_models_v2.types.presigned_s3_url.PresignedS3Url"
    ]
    """<p>The presigned URL link of the recommended bot definition.</p>"""
    associated_transcripts_url: NotRequired[
        "capo_lex_models_v2.types.presigned_s3_url.PresignedS3Url"
    ]
    """<p>The presigned url link of the associated transcript.</p>"""
    statistics: NotRequired[
        "capo_lex_models_v2.types.bot_recommendation_result_statistics.BotRecommendationResultStatistics"
    ]
    """<p>The statistical summary of the bot recommendation results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BotRecommendationResults:
    out: BotRecommendationResults = {}  # type: ignore[typeddict-item]
    if data.get("botLocaleExportUrl") is not None:
        out["bot_locale_export_url"] = data["botLocaleExportUrl"]
    if data.get("associatedTranscriptsUrl") is not None:
        out["associated_transcripts_url"] = data["associatedTranscriptsUrl"]
    if data.get("statistics") is not None:
        import capo_lex_models_v2.types.bot_recommendation_result_statistics

        out["statistics"] = (
            capo_lex_models_v2.types.bot_recommendation_result_statistics._deserialize_json(
                data["statistics"]
            )
        )
    return out
