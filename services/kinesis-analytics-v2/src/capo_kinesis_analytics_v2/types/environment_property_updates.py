"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#EnvironmentPropertyUpdates``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.property_groups


class EnvironmentPropertyUpdates(TypedDict, closed=True):
    property_groups: "capo_kinesis_analytics_v2.types.property_groups.PropertyGroups"
    """<p>Describes updates to the execution property groups.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EnvironmentPropertyUpdates) -> dict:
    out: dict = {}
    import capo_kinesis_analytics_v2.types.property_groups

    out["PropertyGroups"] = (
        capo_kinesis_analytics_v2.types.property_groups._serialize_aws_json_1_1(
            value["property_groups"]
        )
    )
    return out
