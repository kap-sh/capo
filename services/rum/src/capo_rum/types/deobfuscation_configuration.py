"""Generated from Smithy shape ``com.amazonaws.rum#DeobfuscationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rum.types.java_script_source_maps


class DeobfuscationConfiguration(TypedDict, closed=True):
    java_script_source_maps: NotRequired[
        "capo_rum.types.java_script_source_maps.JavaScriptSourceMaps"
    ]
    """<p> A structure that contains the configuration for how an app monitor can unminify JavaScript error stack traces using source maps. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeobfuscationConfiguration) -> dict:
    out: dict = {}
    if "java_script_source_maps" in value:
        import capo_rum.types.java_script_source_maps

        out["JavaScriptSourceMaps"] = (
            capo_rum.types.java_script_source_maps._serialize_json(
                value["java_script_source_maps"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DeobfuscationConfiguration:
    out: DeobfuscationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("JavaScriptSourceMaps") is not None:
        import capo_rum.types.java_script_source_maps

        out["java_script_source_maps"] = (
            capo_rum.types.java_script_source_maps._deserialize_json(
                data["JavaScriptSourceMaps"]
            )
        )
    return out
