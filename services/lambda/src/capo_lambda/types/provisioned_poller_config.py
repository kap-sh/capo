"""Generated from Smithy shape ``com.amazonaws.lambda#ProvisionedPollerConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.maximum_number_of_pollers
    import capo_lambda.types.minimum_number_of_pollers
    import capo_lambda.types.provisioned_poller_group_name


class ProvisionedPollerConfig(TypedDict, closed=True):
    minimum_pollers: NotRequired[
        "capo_lambda.types.minimum_number_of_pollers.MinimumNumberOfPollers"
    ]
    """<p>The minimum number of event pollers this event source can scale down to. For Amazon SQS events source mappings, default is 2, and minimum 2 required. For Amazon MSK and self-managed Apache Kafka event source mappings, default is 1.</p>"""
    maximum_pollers: NotRequired[
        "capo_lambda.types.maximum_number_of_pollers.MaximumNumberOfPollers"
    ]
    """<p>The maximum number of event pollers this event source can scale up to. For Amazon SQS event source mappings, the accepted range is between 2 and 10,000, with a default of 200. For Amazon MSK and self-managed Apache Kafka event source mappings, the accepted range is between 1 and 2,000, with a default of 200.</p>"""
    poller_group_name: NotRequired[
        "capo_lambda.types.provisioned_poller_group_name.ProvisionedPollerGroupName"
    ]
    """<p>(Amazon MSK and self-managed Apache Kafka) The name of the provisioned poller group. Use this option to group multiple ESMs within the event source's VPC to share Event Poller Unit (EPU) capacity. You can use this option to optimize Provisioned mode costs for your ESMs. You can group up to 100 ESMs per poller group and aggregate maximum pollers across all ESMs in a group cannot exceed 2000.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProvisionedPollerConfig) -> dict:
    out: dict = {}
    if "minimum_pollers" in value:
        out["MinimumPollers"] = value["minimum_pollers"]
    if "maximum_pollers" in value:
        out["MaximumPollers"] = value["maximum_pollers"]
    if "poller_group_name" in value:
        out["PollerGroupName"] = value["poller_group_name"]
    return out


def _deserialize_json(data: dict) -> ProvisionedPollerConfig:
    out: ProvisionedPollerConfig = {}  # type: ignore[typeddict-item]
    if data.get("MinimumPollers") is not None:
        out["minimum_pollers"] = data["MinimumPollers"]
    if data.get("MaximumPollers") is not None:
        out["maximum_pollers"] = data["MaximumPollers"]
    if data.get("PollerGroupName") is not None:
        out["poller_group_name"] = data["PollerGroupName"]
    return out
