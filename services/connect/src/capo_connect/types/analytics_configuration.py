"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.language_configuration
    import capo_connect.types.redaction_configuration
    import capo_connect.types.rules_configuration
    import capo_connect.types.sentiment_configuration
    import capo_connect.types.summary_configuration


class AnalyticsConfiguration(TypedDict, closed=True):
    language_configuration: (
        "capo_connect.types.language_configuration.LanguageConfiguration"
    )
    """<p>The language configuration for conversational analytics.</p>"""
    redaction_configuration: (
        "capo_connect.types.redaction_configuration.RedactionConfiguration"
    )
    """<p>The redaction configuration for conversational analytics.</p>"""
    sentiment_configuration: (
        "capo_connect.types.sentiment_configuration.SentimentConfiguration"
    )
    """<p>The sentiment configuration for conversational analytics.</p>"""
    summary_configuration: (
        "capo_connect.types.summary_configuration.SummaryConfiguration"
    )
    """<p>The summary configuration for conversational analytics.</p>"""
    rules_configuration: "capo_connect.types.rules_configuration.RulesConfiguration"
    """<p>The rules configuration for conversational analytics.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsConfiguration) -> dict:
    out: dict = {}
    import capo_connect.types.language_configuration

    out["LanguageConfiguration"] = (
        capo_connect.types.language_configuration._serialize_json(
            value["language_configuration"]
        )
    )
    import capo_connect.types.redaction_configuration

    out["RedactionConfiguration"] = (
        capo_connect.types.redaction_configuration._serialize_json(
            value["redaction_configuration"]
        )
    )
    import capo_connect.types.sentiment_configuration

    out["SentimentConfiguration"] = (
        capo_connect.types.sentiment_configuration._serialize_json(
            value["sentiment_configuration"]
        )
    )
    import capo_connect.types.summary_configuration

    out["SummaryConfiguration"] = (
        capo_connect.types.summary_configuration._serialize_json(
            value["summary_configuration"]
        )
    )
    import capo_connect.types.rules_configuration

    out["RulesConfiguration"] = capo_connect.types.rules_configuration._serialize_json(
        value["rules_configuration"]
    )
    return out
