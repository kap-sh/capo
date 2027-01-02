"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TextLogSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_lex_models_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lex_models_v2.types.boolean
    import capo_lex_models_v2.types.boxed_boolean
    import capo_lex_models_v2.types.text_log_destination


class TextLogSetting(TypedDict, closed=True):
    enabled: "capo_lex_models_v2.types.boolean.Boolean"
    """<p>Determines whether conversation logs should be stored for an alias.</p>"""
    destination: "capo_lex_models_v2.types.text_log_destination.TextLogDestination"
    selective_logging_enabled: NotRequired[
        "capo_lex_models_v2.types.boxed_boolean.BoxedBoolean"
    ]
    """<p>The option to enable selective conversation log capture for text.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TextLogSetting) -> dict:
    out: dict = {}
    out["enabled"] = value.get("enabled", False)
    import capo_lex_models_v2.types.text_log_destination

    out["destination"] = capo_lex_models_v2.types.text_log_destination._serialize_json(
        value["destination"]
    )
    if "selective_logging_enabled" in value:
        out["selectiveLoggingEnabled"] = value["selective_logging_enabled"]
    return out


def _deserialize_json(data: dict) -> TextLogSetting:
    out: TextLogSetting = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    if data.get("destination") is not None:
        import capo_lex_models_v2.types.text_log_destination

        out["destination"] = (
            capo_lex_models_v2.types.text_log_destination._deserialize_json(
                data["destination"]
            )
        )
    else:
        raise DeserializationError("TextLogSetting.destination required")
    if data.get("selectiveLoggingEnabled") is not None:
        out["selective_logging_enabled"] = data["selectiveLoggingEnabled"]
    return out
