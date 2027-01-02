"""Generated from Smithy shape ``com.amazonaws.mq#CreateConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string
    import capo_mq.types.__timestamp_iso8601
    import capo_mq.types.authentication_strategy
    import capo_mq.types.configuration_revision


class CreateConfigurationResponse(TypedDict, closed=True):
    arn: NotRequired["capo_mq.types.__string.__string"]
    """<p>Required. The Amazon Resource Name (ARN) of the configuration.</p>"""
    authentication_strategy: NotRequired[
        "capo_mq.types.authentication_strategy.AuthenticationStrategy"
    ]
    """<p>Optional. The authentication strategy associated with the configuration. The default is SIMPLE.</p>"""
    created: NotRequired["capo_mq.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>Required. The date and time of the configuration.</p>"""
    id: NotRequired["capo_mq.types.__string.__string"]
    """<p>Required. The unique ID that Amazon MQ generates for the configuration.</p>"""
    latest_revision: NotRequired[
        "capo_mq.types.configuration_revision.ConfigurationRevision"
    ]
    """<p>The latest revision of the configuration.</p>"""
    name: NotRequired["capo_mq.types.__string.__string"]
    """<p>Required. The name of the configuration. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 1-150 characters long.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConfigurationResponse:
    out: CreateConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("authenticationStrategy") is not None:
        import capo_mq.types.authentication_strategy

        out["authentication_strategy"] = (
            capo_mq.types.authentication_strategy._deserialize_json(
                data["authenticationStrategy"]
            )
        )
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
    return out
