"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TextLogDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_lex_models_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lex_models_v2.types.cloud_watch_log_group_log_destination


class TextLogDestination(TypedDict, closed=True):
    cloud_watch: "capo_lex_models_v2.types.cloud_watch_log_group_log_destination.CloudWatchLogGroupLogDestination"
    """<p>Defines the Amazon CloudWatch Logs log group where text and metadata logs are delivered.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TextLogDestination) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.cloud_watch_log_group_log_destination

    out["cloudWatch"] = (
        capo_lex_models_v2.types.cloud_watch_log_group_log_destination._serialize_json(
            value["cloud_watch"]
        )
    )
    return out


def _deserialize_json(data: dict) -> TextLogDestination:
    out: TextLogDestination = {}  # type: ignore[typeddict-item]
    if data.get("cloudWatch") is not None:
        import capo_lex_models_v2.types.cloud_watch_log_group_log_destination

        out["cloud_watch"] = (
            capo_lex_models_v2.types.cloud_watch_log_group_log_destination._deserialize_json(
                data["cloudWatch"]
            )
        )
    else:
        raise DeserializationError("TextLogDestination.cloud_watch required")
    return out
