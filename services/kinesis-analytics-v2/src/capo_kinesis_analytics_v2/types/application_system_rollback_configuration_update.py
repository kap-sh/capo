"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ApplicationSystemRollbackConfigurationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.boolean_object


class ApplicationSystemRollbackConfigurationUpdate(TypedDict, closed=True):
    rollback_enabled_update: (
        "capo_kinesis_analytics_v2.types.boolean_object.BooleanObject"
    )
    """<p>Describes whether system rollbacks are enabled for a Managed Service for Apache Flink application.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: ApplicationSystemRollbackConfigurationUpdate,
) -> dict:
    out: dict = {}
    out["RollbackEnabledUpdate"] = value["rollback_enabled_update"]
    return out
