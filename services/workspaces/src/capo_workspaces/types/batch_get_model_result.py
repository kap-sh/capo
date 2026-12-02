"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetModelResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.model_error_list
    import capo_workspaces.types.model_list


class BatchGetModelResult(TypedDict, closed=True):
    models: "capo_workspaces.types.model_list.ModelList"
    """<p>The models.</p>"""
    errors: "capo_workspaces.types.model_error_list.ModelErrorList"
    """<p>The identifiers that the service couldn't return, with the reason for each.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BatchGetModelResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.model_list

    out["Models"] = capo_workspaces.types.model_list.serialize_aws_json_1_1(
        value["models"]
    )
    import capo_workspaces.types.model_error_list

    out["Errors"] = capo_workspaces.types.model_error_list.serialize_aws_json_1_1(
        value["errors"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> BatchGetModelResult:
    out: BatchGetModelResult = {}  # type: ignore[typeddict-item]
    if data.get("Models") is not None:
        import capo_workspaces.types.model_list

        out["models"] = capo_workspaces.types.model_list.deserialize_aws_json_1_1(
            data["Models"]
        )
    else:
        out["models"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.model_error_list

        out["errors"] = capo_workspaces.types.model_error_list.deserialize_aws_json_1_1(
            data["Errors"]
        )
    else:
        out["errors"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetModelResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.model_list

    out["Models"] = capo_workspaces.types.model_list.serialize_cbor(value["models"])
    import capo_workspaces.types.model_error_list

    out["Errors"] = capo_workspaces.types.model_error_list.serialize_cbor(
        value["errors"]
    )
    return out


def deserialize_cbor(data: dict) -> BatchGetModelResult:
    out: BatchGetModelResult = {}  # type: ignore[typeddict-item]
    if data.get("Models") is not None:
        import capo_workspaces.types.model_list

        out["models"] = capo_workspaces.types.model_list.deserialize_cbor(
            data["Models"]
        )
    else:
        out["models"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.model_error_list

        out["errors"] = capo_workspaces.types.model_error_list.deserialize_cbor(
            data["Errors"]
        )
    else:
        out["errors"] = []
    return out
