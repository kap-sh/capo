"""Generated from Smithy shape ``com.amazonaws.braket#AlgorithmSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_braket.types.container_image
    import capo_braket.types.script_mode_config


class AlgorithmSpecification(TypedDict, closed=True):
    script_mode_config: NotRequired[
        "capo_braket.types.script_mode_config.ScriptModeConfig"
    ]
    """<p>Configures the paths to the Python scripts used for entry and training.</p>"""
    container_image: NotRequired["capo_braket.types.container_image.ContainerImage"]
    """<p>The container image used to create an Amazon Braket hybrid job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AlgorithmSpecification) -> dict:
    out: dict = {}
    if "script_mode_config" in value:
        import capo_braket.types.script_mode_config

        out["scriptModeConfig"] = capo_braket.types.script_mode_config._serialize_json(
            value["script_mode_config"]
        )
    if "container_image" in value:
        import capo_braket.types.container_image

        out["containerImage"] = capo_braket.types.container_image._serialize_json(
            value["container_image"]
        )
    return out


def _deserialize_json(data: dict) -> AlgorithmSpecification:
    out: AlgorithmSpecification = {}  # type: ignore[typeddict-item]
    if data.get("scriptModeConfig") is not None:
        import capo_braket.types.script_mode_config

        out["script_mode_config"] = (
            capo_braket.types.script_mode_config._deserialize_json(
                data["scriptModeConfig"]
            )
        )
    if data.get("containerImage") is not None:
        import capo_braket.types.container_image

        out["container_image"] = capo_braket.types.container_image._deserialize_json(
            data["containerImage"]
        )
    return out
