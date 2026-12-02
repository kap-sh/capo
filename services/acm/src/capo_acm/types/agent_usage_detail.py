"""Generated from Smithy shape ``com.amazonaws.acm#AgentUsageDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import DeserializationError, SerializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.agent_automation_detail
    import capo_acm.types.agent_discovery_detail


class AgentUsageDetailDiscoveryMember(TypedDict, closed=True):
    Discovery: "capo_acm.types.agent_discovery_detail.AgentDiscoveryDetail"


class AgentUsageDetailAutomationMember(TypedDict, closed=True):
    Automation: "capo_acm.types.agent_automation_detail.AgentAutomationDetail"


AgentUsageDetail: TypeAlias = (
    AgentUsageDetailDiscoveryMember
    | AgentUsageDetailAutomationMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgentUsageDetail) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AgentUsageDetail: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Discovery" in value:
        import capo_acm.types.agent_discovery_detail

        return {
            "Discovery": capo_acm.types.agent_discovery_detail.serialize_aws_json_1_1(
                value["Discovery"]
            )
        }
    elif "Automation" in value:
        import capo_acm.types.agent_automation_detail

        return {
            "Automation": capo_acm.types.agent_automation_detail.serialize_aws_json_1_1(
                value["Automation"]
            )
        }
    else:
        raise SerializationError("AgentUsageDetail: no variant present")


def deserialize_aws_json_1_1(data: dict) -> AgentUsageDetail:
    if data.get("Discovery") is not None:
        import capo_acm.types.agent_discovery_detail

        return {
            "Discovery": capo_acm.types.agent_discovery_detail.deserialize_aws_json_1_1(
                data["Discovery"]
            )
        }
    elif data.get("Automation") is not None:
        import capo_acm.types.agent_automation_detail

        return {
            "Automation": capo_acm.types.agent_automation_detail.deserialize_aws_json_1_1(
                data["Automation"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AgentUsageDetail: no recognized variant key")
