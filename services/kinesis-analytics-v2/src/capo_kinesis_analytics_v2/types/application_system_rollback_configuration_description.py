"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ApplicationSystemRollbackConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.boolean_object


class ApplicationSystemRollbackConfigurationDescription(TypedDict, closed=True):
    rollback_enabled: "capo_kinesis_analytics_v2.types.boolean_object.BooleanObject"
    """<p>Describes whether system rollbacks are enabled for a Managed Service for Apache Flink application.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ApplicationSystemRollbackConfigurationDescription:
    out: ApplicationSystemRollbackConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("RollbackEnabled") is not None:
        out["rollback_enabled"] = data["RollbackEnabled"]
    else:
        out["rollback_enabled"] = False
    return out
