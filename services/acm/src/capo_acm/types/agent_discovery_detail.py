"""Generated from Smithy shape ``com.amazonaws.acm#AgentDiscoveryDetail``."""

from typing_extensions import NotRequired, TypedDict


class AgentDiscoveryDetail(TypedDict, closed=True):
    port: "int"
    """The TCP or UDP port the certificate was observed on."""
    server_name: NotRequired["str"]
    """The Server Name Indication (SNI) server name the certificate was served for, when the provider reported one."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgentDiscoveryDetail) -> dict:
    out: dict = {}
    out["Port"] = value["port"]
    if "server_name" in value:
        out["ServerName"] = value["server_name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AgentDiscoveryDetail:
    out: AgentDiscoveryDetail = {}  # type: ignore[typeddict-item]
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    else:
        out["port"] = 0
    if data.get("ServerName") is not None:
        out["server_name"] = data["ServerName"]
    return out
