"""Generated from Smithy shape ``com.amazonaws.bedrock#UpdateProjectRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.project_data_retention
    import capo_bedrock.types.project_identifier
    import capo_bedrock.types.project_name


class UpdateProjectRequest(TypedDict, closed=True):
    project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier"
    """<p>The id or ARN of the project to update.</p>"""
    name: NotRequired["capo_bedrock.types.project_name.ProjectName"]
    """<p>The project's new display name. Specify this field only when <code>dataRetention</code> is omitted. Project names do not have to be unique.</p>"""
    data_retention: NotRequired[
        "capo_bedrock.types.project_data_retention.ProjectDataRetention"
    ]
    """<p>The project's new data-retention mode. Must be set on its own.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateProjectRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "data_retention" in value:
        import capo_bedrock.types.project_data_retention

        out["dataRetention"] = (
            capo_bedrock.types.project_data_retention._serialize_json(
                value["data_retention"]
            )
        )
    return out


def _redact_sensitive(value: UpdateProjectRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out
