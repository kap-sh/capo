"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#CreateS3TableIntegrationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.resource_arn


class CreateS3TableIntegrationOutput(TypedDict, closed=True):
    arn: NotRequired["capo_observabilityadmin.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the created S3 Table integration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateS3TableIntegrationOutput:
    out: CreateS3TableIntegrationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
