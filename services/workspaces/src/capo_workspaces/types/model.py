"""Generated from Smithy shape ``com.amazonaws.workspaces#Model``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.model_id
    import capo_workspaces.types.model_name


class Model(TypedDict, closed=True):
    model_id: "capo_workspaces.types.model_id.ModelId"
    """<p>The identifier of the model.</p>"""
    name: "capo_workspaces.types.model_name.ModelName"
    """<p>The name of the model.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: Model) -> dict:
    out: dict = {}
    out["ModelId"] = value["model_id"]
    out["Name"] = value["name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> Model:
    out: Model = {}  # type: ignore[typeddict-item]
    if data.get("ModelId") is not None:
        out["model_id"] = data["ModelId"]
    else:
        out["model_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Model) -> dict:
    out: dict = {}
    out["ModelId"] = value["model_id"]
    out["Name"] = value["name"]
    return out


def deserialize_cbor(data: dict) -> Model:
    out: Model = {}  # type: ignore[typeddict-item]
    if data.get("ModelId") is not None:
        out["model_id"] = data["ModelId"]
    else:
        out["model_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out
