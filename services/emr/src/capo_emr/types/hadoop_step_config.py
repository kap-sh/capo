"""Generated from Smithy shape ``com.amazonaws.emr#HadoopStepConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.string
    import capo_emr.types.string_list
    import capo_emr.types.string_map


class HadoopStepConfig(TypedDict, closed=True):
    jar: NotRequired["capo_emr.types.string.String"]
    """<p>The path to the JAR file that runs during the step.</p>"""
    properties: NotRequired["capo_emr.types.string_map.StringMap"]
    """<p>The list of Java properties that are set when the step runs. You can use these properties to pass key-value pairs to your main function.</p>"""
    main_class: NotRequired["capo_emr.types.string.String"]
    """<p>The name of the main class in the specified Java file. If not specified, the JAR file should specify a main class in its manifest file.</p>"""
    args: NotRequired["capo_emr.types.string_list.StringList"]
    """<p>The list of command line arguments to pass to the JAR file's main function for execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HadoopStepConfig:
    out: HadoopStepConfig = {}  # type: ignore[typeddict-item]
    if data.get("Jar") is not None:
        out["jar"] = data["Jar"]
    if data.get("Properties") is not None:
        import capo_emr.types.string_map

        out["properties"] = capo_emr.types.string_map._deserialize_aws_json_1_1(
            data["Properties"]
        )
    if data.get("MainClass") is not None:
        out["main_class"] = data["MainClass"]
    if data.get("Args") is not None:
        import capo_emr.types.string_list

        out["args"] = capo_emr.types.string_list._deserialize_aws_json_1_1(data["Args"])
    return out
