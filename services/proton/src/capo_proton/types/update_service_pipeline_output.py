"""Generated from Smithy shape ``com.amazonaws.proton#UpdateServicePipelineOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_proton.errors import DeserializationError

if TYPE_CHECKING:
    import capo_proton.types.service_pipeline


class UpdateServicePipelineOutput(TypedDict, closed=True):
    pipeline: "capo_proton.types.service_pipeline.ServicePipeline"
    """<p>The pipeline details that are returned by Proton.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateServicePipelineOutput:
    out: UpdateServicePipelineOutput = {}  # type: ignore[typeddict-item]
    if data.get("pipeline") is not None:
        import capo_proton.types.service_pipeline

        out["pipeline"] = capo_proton.types.service_pipeline._deserialize_aws_json_1_0(
            data["pipeline"]
        )
    else:
        raise DeserializationError("UpdateServicePipelineOutput.pipeline required")
    return out


def _redact_sensitive(value: UpdateServicePipelineOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "pipeline" in value:
        import capo_proton.types.service_pipeline

        out["pipeline"] = capo_proton.types.service_pipeline._redact_sensitive(
            value["pipeline"]
        )
    return out
