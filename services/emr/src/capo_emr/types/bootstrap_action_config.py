"""Generated from Smithy shape ``com.amazonaws.emr#BootstrapActionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.script_bootstrap_action_config
    import capo_emr.types.xml_string_max_len256


class BootstrapActionConfig(TypedDict, closed=True):
    name: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The name of the bootstrap action.</p>"""
    script_bootstrap_action: NotRequired[
        "capo_emr.types.script_bootstrap_action_config.ScriptBootstrapActionConfig"
    ]
    """<p>The script run by the bootstrap action.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BootstrapActionConfig) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "script_bootstrap_action" in value:
        import capo_emr.types.script_bootstrap_action_config

        out["ScriptBootstrapAction"] = (
            capo_emr.types.script_bootstrap_action_config._serialize_aws_json_1_1(
                value["script_bootstrap_action"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> BootstrapActionConfig:
    out: BootstrapActionConfig = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ScriptBootstrapAction") is not None:
        import capo_emr.types.script_bootstrap_action_config

        out["script_bootstrap_action"] = (
            capo_emr.types.script_bootstrap_action_config._deserialize_aws_json_1_1(
                data["ScriptBootstrapAction"]
            )
        )
    return out
