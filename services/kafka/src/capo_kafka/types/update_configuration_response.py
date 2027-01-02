"""Generated from Smithy shape ``com.amazonaws.kafka#UpdateConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.configuration_revision


class UpdateConfigurationResponse(TypedDict, closed=True):
    arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the configuration.</p>"""
    latest_revision: NotRequired[
        "capo_kafka.types.configuration_revision.ConfigurationRevision"
    ]
    """<p>Latest revision of the configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateConfigurationResponse:
    out: UpdateConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("latestRevision") is not None:
        import capo_kafka.types.configuration_revision

        out["latest_revision"] = (
            capo_kafka.types.configuration_revision._deserialize_json(
                data["latestRevision"]
            )
        )
    return out
