"""Generated from Smithy shape ``com.amazonaws.mailmanager#AgentCoreRuntimeReplyEngine``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.agent_runtime_arn
    import capo_mailmanager.types.agent_runtime_qualifier


class AgentCoreRuntimeReplyEngine(TypedDict, closed=True):
    agent_runtime_arn: "capo_mailmanager.types.agent_runtime_arn.AgentRuntimeArn"
    """<p>The Amazon Resource Name (ARN) of the AgentCore Runtime that generates the reply.</p>"""
    runtime_qualifier: NotRequired[
        "capo_mailmanager.types.agent_runtime_qualifier.AgentRuntimeQualifier"
    ]
    """<p>The name of the AgentCore Runtime endpoint. AgentCore uses <code>DEFAULT</code> when you omit this value.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AgentCoreRuntimeReplyEngine) -> dict:
    out: dict = {}
    out["AgentRuntimeArn"] = value["agent_runtime_arn"]
    if "runtime_qualifier" in value:
        out["RuntimeQualifier"] = value["runtime_qualifier"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> AgentCoreRuntimeReplyEngine:
    out: AgentCoreRuntimeReplyEngine = {}  # type: ignore[typeddict-item]
    if data.get("AgentRuntimeArn") is not None:
        out["agent_runtime_arn"] = data["AgentRuntimeArn"]
    else:
        out["agent_runtime_arn"] = ""
    if data.get("RuntimeQualifier") is not None:
        out["runtime_qualifier"] = data["RuntimeQualifier"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgentCoreRuntimeReplyEngine) -> dict:
    out: dict = {}
    out["AgentRuntimeArn"] = value["agent_runtime_arn"]
    if "runtime_qualifier" in value:
        out["RuntimeQualifier"] = value["runtime_qualifier"]
    return out


def _deserialize_cbor(data: dict) -> AgentCoreRuntimeReplyEngine:
    out: AgentCoreRuntimeReplyEngine = {}  # type: ignore[typeddict-item]
    if data.get("AgentRuntimeArn") is not None:
        out["agent_runtime_arn"] = data["AgentRuntimeArn"]
    else:
        out["agent_runtime_arn"] = ""
    if data.get("RuntimeQualifier") is not None:
        out["runtime_qualifier"] = data["RuntimeQualifier"]
    return out
