"""Generated from Smithy shape ``com.amazonaws.workspaces#ModelError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_batch_error_message
    import capo_workspaces.types.model_error_code
    import capo_workspaces.types.model_id


class ModelError(TypedDict, closed=True):
    model_id: "capo_workspaces.types.model_id.ModelId"
    """<p>The identifier of the model.</p>"""
    error_code: "capo_workspaces.types.model_error_code.ModelErrorCode"
    """<p>The reason that the service couldn't return the item. <code>NOT_FOUND</code> indicates that the item doesn't exist or isn't available to your account.</p>"""
    message: (
        "capo_workspaces.types.agentic_batch_error_message.AgenticBatchErrorMessage"
    )
    """<p>A description of the error.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ModelError) -> dict:
    out: dict = {}
    out["ModelId"] = value["model_id"]
    import capo_workspaces.types.model_error_code

    out["ErrorCode"] = capo_workspaces.types.model_error_code.serialize_aws_json_1_1(
        value["error_code"]
    )
    out["Message"] = value["message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ModelError:
    out: ModelError = {}  # type: ignore[typeddict-item]
    if data.get("ModelId") is not None:
        out["model_id"] = data["ModelId"]
    else:
        out["model_id"] = ""
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.model_error_code

        out["error_code"] = (
            capo_workspaces.types.model_error_code.deserialize_aws_json_1_1(
                data["ErrorCode"]
            )
        )
    else:
        import typing

        out["error_code"] = typing.cast(
            "capo_workspaces.types.model_error_code.ModelErrorCode", ""
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ModelError) -> dict:
    out: dict = {}
    out["ModelId"] = value["model_id"]
    import capo_workspaces.types.model_error_code

    out["ErrorCode"] = capo_workspaces.types.model_error_code.serialize_cbor(
        value["error_code"]
    )
    out["Message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> ModelError:
    out: ModelError = {}  # type: ignore[typeddict-item]
    if data.get("ModelId") is not None:
        out["model_id"] = data["ModelId"]
    else:
        out["model_id"] = ""
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.model_error_code

        out["error_code"] = capo_workspaces.types.model_error_code.deserialize_cbor(
            data["ErrorCode"]
        )
    else:
        import typing

        out["error_code"] = typing.cast(
            "capo_workspaces.types.model_error_code.ModelErrorCode", ""
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out
