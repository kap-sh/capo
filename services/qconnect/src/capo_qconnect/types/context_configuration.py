"""Generated from Smithy shape ``com.amazonaws.qconnect#ContextConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.context_configuration_list
    import capo_qconnect.types.max_merged_context_characters


class ContextConfiguration(TypedDict, closed=True):
    entries: "capo_qconnect.types.context_configuration_list.ContextConfigurationList"
    """<p>The context sources for the AI Agent. You can configure between 1 and 20 context sources.</p>"""
    max_merged_context_characters: NotRequired[
        "capo_qconnect.types.max_merged_context_characters.MaxMergedContextCharacters"
    ]
    """Maximum size in characters of the merged context. Absent means the service merged-context default of 150000 characters applies"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContextConfiguration) -> dict:
    out: dict = {}
    import capo_qconnect.types.context_configuration_list

    out["entries"] = capo_qconnect.types.context_configuration_list._serialize_json(
        value["entries"]
    )
    if "max_merged_context_characters" in value:
        out["maxMergedContextCharacters"] = value["max_merged_context_characters"]
    return out


def _deserialize_json(data: dict) -> ContextConfiguration:
    out: ContextConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("entries") is not None:
        import capo_qconnect.types.context_configuration_list

        out["entries"] = (
            capo_qconnect.types.context_configuration_list._deserialize_json(
                data["entries"]
            )
        )
    else:
        out["entries"] = []
    if data.get("maxMergedContextCharacters") is not None:
        out["max_merged_context_characters"] = data["maxMergedContextCharacters"]
    return out


def _redact_sensitive(value: ContextConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "entries" in value:
        import capo_qconnect.types.context_configuration_list

        out["entries"] = (
            capo_qconnect.types.context_configuration_list._redact_sensitive(
                value["entries"]
            )
        )
    return out
