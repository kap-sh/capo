"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetModelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.model_lookup_id_list


class BatchGetModelRequest(TypedDict, closed=True):
    model_ids: "capo_workspaces.types.model_lookup_id_list.ModelLookupIdList"
    """<p>The identifiers of the models to describe. If you specify an identifier more than once, the response includes it only once.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BatchGetModelRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.model_lookup_id_list

    out["ModelIds"] = capo_workspaces.types.model_lookup_id_list.serialize_aws_json_1_1(
        value["model_ids"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> BatchGetModelRequest:
    out: BatchGetModelRequest = {}  # type: ignore[typeddict-item]
    if data.get("ModelIds") is not None:
        import capo_workspaces.types.model_lookup_id_list

        out["model_ids"] = (
            capo_workspaces.types.model_lookup_id_list.deserialize_aws_json_1_1(
                data["ModelIds"]
            )
        )
    else:
        out["model_ids"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetModelRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.model_lookup_id_list

    out["ModelIds"] = capo_workspaces.types.model_lookup_id_list.serialize_cbor(
        value["model_ids"]
    )
    return out


def deserialize_cbor(data: dict) -> BatchGetModelRequest:
    out: BatchGetModelRequest = {}  # type: ignore[typeddict-item]
    if data.get("ModelIds") is not None:
        import capo_workspaces.types.model_lookup_id_list

        out["model_ids"] = capo_workspaces.types.model_lookup_id_list.deserialize_cbor(
            data["ModelIds"]
        )
    else:
        out["model_ids"] = []
    return out
