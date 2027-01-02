"""Generated from Smithy shape ``com.amazonaws.emr#Application``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.string
    import capo_emr.types.string_list
    import capo_emr.types.string_map


class Application(TypedDict, closed=True):
    name: NotRequired["capo_emr.types.string.String"]
    """<p>The name of the application.</p>"""
    version: NotRequired["capo_emr.types.string.String"]
    """<p>The version of the application.</p>"""
    args: NotRequired["capo_emr.types.string_list.StringList"]
    """<p>Arguments for Amazon EMR to pass to the application.</p>"""
    additional_info: NotRequired["capo_emr.types.string_map.StringMap"]
    """<p>This option is for advanced users only. This is meta information about third-party applications that third-party vendors use for testing purposes.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Application) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "version" in value:
        out["Version"] = value["version"]
    if "args" in value:
        import capo_emr.types.string_list

        out["Args"] = capo_emr.types.string_list._serialize_aws_json_1_1(value["args"])
    if "additional_info" in value:
        import capo_emr.types.string_map

        out["AdditionalInfo"] = capo_emr.types.string_map._serialize_aws_json_1_1(
            value["additional_info"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> Application:
    out: Application = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("Args") is not None:
        import capo_emr.types.string_list

        out["args"] = capo_emr.types.string_list._deserialize_aws_json_1_1(data["Args"])
    if data.get("AdditionalInfo") is not None:
        import capo_emr.types.string_map

        out["additional_info"] = capo_emr.types.string_map._deserialize_aws_json_1_1(
            data["AdditionalInfo"]
        )
    return out
