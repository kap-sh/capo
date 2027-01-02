"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#VPCFlowLogParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.vpc_flow_log_tag_field_specifications


class VPCFlowLogParameters(TypedDict, closed=True):
    log_format: NotRequired["str"]
    """<p> The format in which VPC Flow Log entries should be logged. </p>"""
    traffic_type: NotRequired["str"]
    """<p> The type of traffic to log (ACCEPT, REJECT, or ALL). </p>"""
    max_aggregation_interval: NotRequired["int"]
    """<p> The maximum interval in seconds between the capture of flow log records. </p>"""
    tag_field_specifications: NotRequired[
        "capo_observabilityadmin.types.vpc_flow_log_tag_field_specifications.VPCFlowLogTagFieldSpecifications"
    ]
    """<p> The tag keys whose values are used to populate the Amazon EC2 tag fields in the flow log records. This parameter is required when <code>LogFormat</code> includes any of the following fields: <code>${interface-tag}</code>, <code>${interface-tag-2}</code>, <code>${instance-tag}</code>, <code>${instance-tag-2}</code>, <code>${asg-tag}</code>, or <code>${asg-tag-2}</code>. </p> <p> Specify one entry for each resource type whose tag fields are used in <code>LogFormat</code>. Don't specify entries for resource types whose tag fields aren't used. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VPCFlowLogParameters) -> dict:
    out: dict = {}
    if "log_format" in value:
        out["LogFormat"] = value["log_format"]
    if "traffic_type" in value:
        out["TrafficType"] = value["traffic_type"]
    if "max_aggregation_interval" in value:
        out["MaxAggregationInterval"] = value["max_aggregation_interval"]
    if "tag_field_specifications" in value:
        import capo_observabilityadmin.types.vpc_flow_log_tag_field_specifications

        out["TagFieldSpecifications"] = (
            capo_observabilityadmin.types.vpc_flow_log_tag_field_specifications._serialize_json(
                value["tag_field_specifications"]
            )
        )
    return out


def _deserialize_json(data: dict) -> VPCFlowLogParameters:
    out: VPCFlowLogParameters = {}  # type: ignore[typeddict-item]
    if data.get("LogFormat") is not None:
        out["log_format"] = data["LogFormat"]
    if data.get("TrafficType") is not None:
        out["traffic_type"] = data["TrafficType"]
    if data.get("MaxAggregationInterval") is not None:
        out["max_aggregation_interval"] = data["MaxAggregationInterval"]
    if data.get("TagFieldSpecifications") is not None:
        import capo_observabilityadmin.types.vpc_flow_log_tag_field_specifications

        out["tag_field_specifications"] = (
            capo_observabilityadmin.types.vpc_flow_log_tag_field_specifications._deserialize_json(
                data["TagFieldSpecifications"]
            )
        )
    return out
