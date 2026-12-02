"""Generated from Smithy shape ``com.amazonaws.bedrock#CreateProjectRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.project_data_retention
    import capo_bedrock.types.project_name
    import capo_bedrock.types.tag_list


class CreateProjectRequest(TypedDict, closed=True):
    name: "capo_bedrock.types.project_name.ProjectName"
    """<p>The display name for the project. Project names do not have to be unique.</p>"""
    tags: NotRequired["capo_bedrock.types.tag_list.TagList"]
    """<p>The tags to associate with the project.</p>"""
    data_retention: NotRequired[
        "capo_bedrock.types.project_data_retention.ProjectDataRetention"
    ]
    """<p>The project's data-retention mode. If you omit this field, Amazon Bedrock sets the mode to <code>inherit</code>. The project then uses the account setting or the model default.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateProjectRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "tags" in value:
        import capo_bedrock.types.tag_list

        out["tags"] = capo_bedrock.types.tag_list.serialize_json(value["tags"])
    if "data_retention" in value:
        import capo_bedrock.types.project_data_retention

        out["dataRetention"] = capo_bedrock.types.project_data_retention.serialize_json(
            value["data_retention"]
        )
    return out


def deserialize_json(data: dict) -> CreateProjectRequest:
    out: CreateProjectRequest = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("tags") is not None:
        import capo_bedrock.types.tag_list

        out["tags"] = capo_bedrock.types.tag_list.deserialize_json(data["tags"])
    if data.get("dataRetention") is not None:
        import capo_bedrock.types.project_data_retention

        out["data_retention"] = (
            capo_bedrock.types.project_data_retention.deserialize_json(
                data["dataRetention"]
            )
        )
    return out


def redact_sensitive(value: CreateProjectRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out
