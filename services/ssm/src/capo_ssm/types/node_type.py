"""Generated from Smithy shape ``com.amazonaws.ssm#NodeType``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_ssm.errors import DeserializationError
from capo_ssm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_ssm.types.instance_info


class NodeTypeInstanceMember(TypedDict, closed=True):
    Instance: "capo_ssm.types.instance_info.InstanceInfo"


NodeType: TypeAlias = NodeTypeInstanceMember | UnknownUnionMember


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NodeType:
    if data.get("Instance") is not None:
        import capo_ssm.types.instance_info

        return {
            "Instance": capo_ssm.types.instance_info._deserialize_aws_json_1_1(
                data["Instance"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("NodeType: no recognized variant key")


def _redact_sensitive(value: NodeType) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "Instance" in value:
        import capo_ssm.types.instance_info

        out["Instance"] = capo_ssm.types.instance_info._redact_sensitive(
            value["Instance"]
        )
    return out
