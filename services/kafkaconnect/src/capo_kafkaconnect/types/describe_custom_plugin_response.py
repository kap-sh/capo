"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#DescribeCustomPluginResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string
    import capo_kafkaconnect.types.__timestamp_iso8601
    import capo_kafkaconnect.types.custom_plugin_revision_summary
    import capo_kafkaconnect.types.custom_plugin_state
    import capo_kafkaconnect.types.state_description


class DescribeCustomPluginResponse(TypedDict, closed=True):
    creation_time: NotRequired[
        "capo_kafkaconnect.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time that the custom plugin was created.</p>"""
    custom_plugin_arn: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the custom plugin.</p>"""
    custom_plugin_state: NotRequired[
        "capo_kafkaconnect.types.custom_plugin_state.CustomPluginState"
    ]
    """<p>The state of the custom plugin.</p>"""
    description: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The description of the custom plugin.</p>"""
    latest_revision: NotRequired[
        "capo_kafkaconnect.types.custom_plugin_revision_summary.CustomPluginRevisionSummary"
    ]
    """<p>The latest successfully created revision of the custom plugin. If there are no successfully created revisions, this field will be absent.</p>"""
    name: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The name of the custom plugin.</p>"""
    state_description: NotRequired[
        "capo_kafkaconnect.types.state_description.StateDescription"
    ]
    """<p>Details about the state of a custom plugin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeCustomPluginResponse:
    out: DescribeCustomPluginResponse = {}  # type: ignore[typeddict-item]
    if data.get("creationTime") is not None:
        import capo_kafkaconnect.types.__timestamp_iso8601

        out["creation_time"] = (
            capo_kafkaconnect.types.__timestamp_iso8601._deserialize_json(
                data["creationTime"]
            )
        )
    if data.get("customPluginArn") is not None:
        out["custom_plugin_arn"] = data["customPluginArn"]
    if data.get("customPluginState") is not None:
        out["custom_plugin_state"] = data["customPluginState"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("latestRevision") is not None:
        import capo_kafkaconnect.types.custom_plugin_revision_summary

        out["latest_revision"] = (
            capo_kafkaconnect.types.custom_plugin_revision_summary._deserialize_json(
                data["latestRevision"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("stateDescription") is not None:
        import capo_kafkaconnect.types.state_description

        out["state_description"] = (
            capo_kafkaconnect.types.state_description._deserialize_json(
                data["stateDescription"]
            )
        )
    return out
