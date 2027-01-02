"""Generated from Smithy shape ``com.amazonaws.emr#Command``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.string
    import capo_emr.types.string_list


class Command(TypedDict, closed=True):
    name: NotRequired["capo_emr.types.string.String"]
    """<p>The name of the command.</p>"""
    script_path: NotRequired["capo_emr.types.string.String"]
    """<p>The Amazon S3 location of the command script.</p>"""
    args: NotRequired["capo_emr.types.string_list.StringList"]
    """<p>Arguments for Amazon EMR to pass to the command for execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Command:
    out: Command = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ScriptPath") is not None:
        out["script_path"] = data["ScriptPath"]
    if data.get("Args") is not None:
        import capo_emr.types.string_list

        out["args"] = capo_emr.types.string_list._deserialize_aws_json_1_1(data["Args"])
    return out
