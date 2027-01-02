"""Generated from Smithy shape ``com.amazonaws.glue#StartWorkflowRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string
    import capo_glue.types.workflow_run_properties


class StartWorkflowRunRequest(TypedDict, closed=True):
    name: "capo_glue.types.name_string.NameString"
    """<p>The name of the workflow to start.</p>"""
    run_properties: NotRequired[
        "capo_glue.types.workflow_run_properties.WorkflowRunProperties"
    ]
    """<p>The workflow run properties for the new workflow run.</p> <p>Run properties may be logged. Do not pass plaintext secrets as properties. Retrieve secrets from a Glue Connection, Amazon Web Services Secrets Manager or other secret management mechanism if you intend to use them within the workflow run.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartWorkflowRunRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "run_properties" in value:
        import capo_glue.types.workflow_run_properties

        out["RunProperties"] = (
            capo_glue.types.workflow_run_properties._serialize_aws_json_1_1(
                value["run_properties"]
            )
        )
    return out
