"""Generated from Smithy shape ``com.amazonaws.mailmanager#ReplyEngine``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mailmanager.errors import DeserializationError, SerializationError
from capo_mailmanager.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mailmanager.types.agent_core_harness_reply_engine
    import capo_mailmanager.types.agent_core_runtime_reply_engine
    import capo_mailmanager.types.lambda_reply_engine


class ReplyEngineLambdaMember(TypedDict, closed=True):
    Lambda: "capo_mailmanager.types.lambda_reply_engine.LambdaReplyEngine"


class ReplyEngineAgentCoreRuntimeMember(TypedDict, closed=True):
    AgentCoreRuntime: "capo_mailmanager.types.agent_core_runtime_reply_engine.AgentCoreRuntimeReplyEngine"


class ReplyEngineAgentCoreHarnessMember(TypedDict, closed=True):
    AgentCoreHarness: "capo_mailmanager.types.agent_core_harness_reply_engine.AgentCoreHarnessReplyEngine"


ReplyEngine: TypeAlias = (
    ReplyEngineLambdaMember
    | ReplyEngineAgentCoreRuntimeMember
    | ReplyEngineAgentCoreHarnessMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReplyEngine) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ReplyEngine: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Lambda" in value:
        import capo_mailmanager.types.lambda_reply_engine

        return {
            "Lambda": capo_mailmanager.types.lambda_reply_engine._serialize_aws_json_1_0(
                value["Lambda"]
            )
        }
    elif "AgentCoreRuntime" in value:
        import capo_mailmanager.types.agent_core_runtime_reply_engine

        return {
            "AgentCoreRuntime": capo_mailmanager.types.agent_core_runtime_reply_engine._serialize_aws_json_1_0(
                value["AgentCoreRuntime"]
            )
        }
    elif "AgentCoreHarness" in value:
        import capo_mailmanager.types.agent_core_harness_reply_engine

        return {
            "AgentCoreHarness": capo_mailmanager.types.agent_core_harness_reply_engine._serialize_aws_json_1_0(
                value["AgentCoreHarness"]
            )
        }
    else:
        raise SerializationError("ReplyEngine: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> ReplyEngine:
    if data.get("Lambda") is not None:
        import capo_mailmanager.types.lambda_reply_engine

        return {
            "Lambda": capo_mailmanager.types.lambda_reply_engine._deserialize_aws_json_1_0(
                data["Lambda"]
            )
        }
    elif data.get("AgentCoreRuntime") is not None:
        import capo_mailmanager.types.agent_core_runtime_reply_engine

        return {
            "AgentCoreRuntime": capo_mailmanager.types.agent_core_runtime_reply_engine._deserialize_aws_json_1_0(
                data["AgentCoreRuntime"]
            )
        }
    elif data.get("AgentCoreHarness") is not None:
        import capo_mailmanager.types.agent_core_harness_reply_engine

        return {
            "AgentCoreHarness": capo_mailmanager.types.agent_core_harness_reply_engine._deserialize_aws_json_1_0(
                data["AgentCoreHarness"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ReplyEngine: no recognized variant key")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ReplyEngine) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ReplyEngine: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Lambda" in value:
        import capo_mailmanager.types.lambda_reply_engine

        return {
            "Lambda": capo_mailmanager.types.lambda_reply_engine._serialize_cbor(
                value["Lambda"]
            )
        }
    elif "AgentCoreRuntime" in value:
        import capo_mailmanager.types.agent_core_runtime_reply_engine

        return {
            "AgentCoreRuntime": capo_mailmanager.types.agent_core_runtime_reply_engine._serialize_cbor(
                value["AgentCoreRuntime"]
            )
        }
    elif "AgentCoreHarness" in value:
        import capo_mailmanager.types.agent_core_harness_reply_engine

        return {
            "AgentCoreHarness": capo_mailmanager.types.agent_core_harness_reply_engine._serialize_cbor(
                value["AgentCoreHarness"]
            )
        }
    else:
        raise SerializationError("ReplyEngine: no variant present")


def _deserialize_cbor(data: dict) -> ReplyEngine:
    if data.get("Lambda") is not None:
        import capo_mailmanager.types.lambda_reply_engine

        return {
            "Lambda": capo_mailmanager.types.lambda_reply_engine._deserialize_cbor(
                data["Lambda"]
            )
        }
    elif data.get("AgentCoreRuntime") is not None:
        import capo_mailmanager.types.agent_core_runtime_reply_engine

        return {
            "AgentCoreRuntime": capo_mailmanager.types.agent_core_runtime_reply_engine._deserialize_cbor(
                data["AgentCoreRuntime"]
            )
        }
    elif data.get("AgentCoreHarness") is not None:
        import capo_mailmanager.types.agent_core_harness_reply_engine

        return {
            "AgentCoreHarness": capo_mailmanager.types.agent_core_harness_reply_engine._deserialize_cbor(
                data["AgentCoreHarness"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ReplyEngine: no recognized variant key")
