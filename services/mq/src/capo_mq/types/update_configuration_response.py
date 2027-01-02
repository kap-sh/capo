"""Generated from Smithy shape ``com.amazonaws.mq#UpdateConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__list_of_sanitization_warning
    import capo_mq.types.__string
    import capo_mq.types.__timestamp_iso8601
    import capo_mq.types.configuration_revision


class UpdateConfigurationResponse(TypedDict, closed=True):
    arn: NotRequired["capo_mq.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the configuration.</p>"""
    created: NotRequired["capo_mq.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>Required. The date and time of the configuration.</p>"""
    id: NotRequired["capo_mq.types.__string.__string"]
    """<p>The unique ID that Amazon MQ generates for the configuration.</p>"""
    latest_revision: NotRequired[
        "capo_mq.types.configuration_revision.ConfigurationRevision"
    ]
    """<p>The latest revision of the configuration.</p>"""
    name: NotRequired["capo_mq.types.__string.__string"]
    """<p>The name of the configuration. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 1-150 characters long.</p>"""
    warnings: NotRequired[
        "capo_mq.types.__list_of_sanitization_warning.__listOfSanitizationWarning"
    ]
    """<p>The list of the first 20 warnings about the configuration elements or attributes that were sanitized.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateConfigurationResponse:
    out: UpdateConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("created") is not None:
        import capo_mq.types.__timestamp_iso8601

        out["created"] = capo_mq.types.__timestamp_iso8601._deserialize_json(
            data["created"]
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("latestRevision") is not None:
        import capo_mq.types.configuration_revision

        out["latest_revision"] = capo_mq.types.configuration_revision._deserialize_json(
            data["latestRevision"]
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("warnings") is not None:
        import capo_mq.types.__list_of_sanitization_warning

        out["warnings"] = (
            capo_mq.types.__list_of_sanitization_warning._deserialize_json(
                data["warnings"]
            )
        )
    return out
