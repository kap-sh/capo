"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#VPCFlowLogTagFieldSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.vpc_flow_log_tag_field_resource_type
    import capo_observabilityadmin.types.vpc_flow_log_tag_keys


class VPCFlowLogTagFieldSpecification(TypedDict, closed=True):
    resource_type: "capo_observabilityadmin.types.vpc_flow_log_tag_field_resource_type.VPCFlowLogTagFieldResourceType"
    """<p> Specify the resource type whose tags are included in the flow log records. Each resource type can appear only once. Valid values are the following: </p> <ul> <li> <p> <code>network-interface</code> - Used for <code>${interface-tag}</code> and <code>${interface-tag-2}</code>. </p> </li> <li> <p> <code>instance</code> - Used for <code>${instance-tag}</code> and <code>${instance-tag-2}</code>. </p> </li> <li> <p> <code>auto-scaling-group</code> - Used for <code>${asg-tag}</code> and <code>${asg-tag-2}</code>. </p> </li> </ul>"""
    tag_keys: "capo_observabilityadmin.types.vpc_flow_log_tag_keys.VPCFlowLogTagKeys"
    """<p> Specify one or two tag keys whose values are included in the flow log records. The first key populates the first tag field of the resource type, for example <code>${instance-tag}</code>. The second key populates the second tag field, for example <code>${instance-tag-2}</code>. </p> <p> The number of keys must equal the number of tag fields for the resource type in <code>LogFormat</code>. You can use the second tag field only together with the first. Each key must be unique within the entry. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VPCFlowLogTagFieldSpecification) -> dict:
    out: dict = {}
    import capo_observabilityadmin.types.vpc_flow_log_tag_field_resource_type

    out["ResourceType"] = (
        capo_observabilityadmin.types.vpc_flow_log_tag_field_resource_type._serialize_json(
            value["resource_type"]
        )
    )
    import capo_observabilityadmin.types.vpc_flow_log_tag_keys

    out["TagKeys"] = (
        capo_observabilityadmin.types.vpc_flow_log_tag_keys._serialize_json(
            value["tag_keys"]
        )
    )
    return out


def _deserialize_json(data: dict) -> VPCFlowLogTagFieldSpecification:
    out: VPCFlowLogTagFieldSpecification = {}  # type: ignore[typeddict-item]
    if data.get("ResourceType") is not None:
        import capo_observabilityadmin.types.vpc_flow_log_tag_field_resource_type

        out["resource_type"] = (
            capo_observabilityadmin.types.vpc_flow_log_tag_field_resource_type._deserialize_json(
                data["ResourceType"]
            )
        )
    else:
        import typing

        out["resource_type"] = typing.cast(
            "capo_observabilityadmin.types.vpc_flow_log_tag_field_resource_type.VPCFlowLogTagFieldResourceType",
            "",
        )
    if data.get("TagKeys") is not None:
        import capo_observabilityadmin.types.vpc_flow_log_tag_keys

        out["tag_keys"] = (
            capo_observabilityadmin.types.vpc_flow_log_tag_keys._deserialize_json(
                data["TagKeys"]
            )
        )
    else:
        out["tag_keys"] = []
    return out
