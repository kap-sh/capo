"""Generated from Smithy shape ``com.amazonaws.pcs#JobSubmitPlugin``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_pcs.errors import DeserializationError

if TYPE_CHECKING:
    import capo_pcs.types.job_submit_plugin_type
    import capo_pcs.types.job_submit_script_source


class JobSubmitPlugin(TypedDict, closed=True):
    name: "str"
    """<p>A unique name for the plugin. The name can be up to 64 characters long. Valid characters are letters, numbers, spaces, underscores (<code>_</code>), and hyphens (<code>-</code>). The first character must be a letter or a number.</p>"""
    type: "capo_pcs.types.job_submit_plugin_type.JobSubmitPluginType"
    """<p>The runtime language used to execute the custom script. Valid values:</p> <ul> <li> <p> <code>STARLARK</code> – The script uses Starlark syntax.</p> </li> </ul>"""
    script_source: "capo_pcs.types.job_submit_script_source.JobSubmitScriptSource"
    """<p>The source location and integrity information for the script.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: JobSubmitPlugin) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_pcs.types.job_submit_plugin_type

    out["type"] = capo_pcs.types.job_submit_plugin_type.serialize_aws_json_1_0(
        value["type"]
    )
    import capo_pcs.types.job_submit_script_source

    out["scriptSource"] = (
        capo_pcs.types.job_submit_script_source.serialize_aws_json_1_0(
            value["script_source"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> JobSubmitPlugin:
    out: JobSubmitPlugin = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("type") is not None:
        import capo_pcs.types.job_submit_plugin_type

        out["type"] = capo_pcs.types.job_submit_plugin_type.deserialize_aws_json_1_0(
            data["type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_pcs.types.job_submit_plugin_type.JobSubmitPluginType", ""
        )
    if data.get("scriptSource") is not None:
        import capo_pcs.types.job_submit_script_source

        out["script_source"] = (
            capo_pcs.types.job_submit_script_source.deserialize_aws_json_1_0(
                data["scriptSource"]
            )
        )
    else:
        raise DeserializationError("JobSubmitPlugin.script_source required")
    return out
