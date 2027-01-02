"""Generated from Smithy shape ``com.amazonaws.mailmanager#AgentCoreHarnessReplyEngine``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.agent_harness_arn
    import capo_mailmanager.types.agent_harness_qualifier


class AgentCoreHarnessReplyEngine(TypedDict, closed=True):
    agent_harness_arn: "capo_mailmanager.types.agent_harness_arn.AgentHarnessArn"
    """<p>The Amazon Resource Name (ARN) of the AgentCore harness that generates the reply.</p>"""
    harness_qualifier: NotRequired[
        "capo_mailmanager.types.agent_harness_qualifier.AgentHarnessQualifier"
    ]
    """<p>The name of the AgentCore harness endpoint. AgentCore uses <code>DEFAULT</code> when you omit this value.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AgentCoreHarnessReplyEngine) -> dict:
    out: dict = {}
    out["AgentHarnessArn"] = value["agent_harness_arn"]
    if "harness_qualifier" in value:
        out["HarnessQualifier"] = value["harness_qualifier"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> AgentCoreHarnessReplyEngine:
    out: AgentCoreHarnessReplyEngine = {}  # type: ignore[typeddict-item]
    if data.get("AgentHarnessArn") is not None:
        out["agent_harness_arn"] = data["AgentHarnessArn"]
    else:
        out["agent_harness_arn"] = ""
    if data.get("HarnessQualifier") is not None:
        out["harness_qualifier"] = data["HarnessQualifier"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgentCoreHarnessReplyEngine) -> dict:
    out: dict = {}
    out["AgentHarnessArn"] = value["agent_harness_arn"]
    if "harness_qualifier" in value:
        out["HarnessQualifier"] = value["harness_qualifier"]
    return out


def _deserialize_cbor(data: dict) -> AgentCoreHarnessReplyEngine:
    out: AgentCoreHarnessReplyEngine = {}  # type: ignore[typeddict-item]
    if data.get("AgentHarnessArn") is not None:
        out["agent_harness_arn"] = data["AgentHarnessArn"]
    else:
        out["agent_harness_arn"] = ""
    if data.get("HarnessQualifier") is not None:
        out["harness_qualifier"] = data["HarnessQualifier"]
    return out
