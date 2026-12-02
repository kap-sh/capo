"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetTaskInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.project_name
    import capo_assurance.types.task_key_list


class BatchGetTaskInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    keys: "capo_assurance.types.task_key_list.TaskKeyList"
    """<p>The tasks to retrieve, 1 to 100 per request. Keys must be unique within a request.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetTaskInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    import capo_assurance.types.task_key_list

    out["keys"] = capo_assurance.types.task_key_list.serialize_cbor(value["keys"])
    return out


def deserialize_cbor(data: dict) -> BatchGetTaskInput:
    out: BatchGetTaskInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("keys") is not None:
        import capo_assurance.types.task_key_list

        out["keys"] = capo_assurance.types.task_key_list.deserialize_cbor(data["keys"])
    else:
        out["keys"] = []
    return out
