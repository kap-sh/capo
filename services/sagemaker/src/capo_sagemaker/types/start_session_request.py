"""Generated from Smithy shape ``com.amazonaws.sagemaker#StartSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.resource_identifier


class StartSessionRequest(TypedDict, closed=True):
    resource_identifier: NotRequired[
        "capo_sagemaker.types.resource_identifier.ResourceIdentifier"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource to which the remote connection will be established. For example, this identifies the specific ARN space application you want to connect to from your local IDE.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartSessionRequest) -> dict:
    out: dict = {}
    if "resource_identifier" in value:
        out["ResourceIdentifier"] = value["resource_identifier"]
    return out
