"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#GetTelemetryEnrichmentStatusOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.aws_resource_explorer_managed_view_arn
    import capo_observabilityadmin.types.telemetry_enrichment_status


class GetTelemetryEnrichmentStatusOutput(TypedDict, closed=True):
    status: NotRequired[
        "capo_observabilityadmin.types.telemetry_enrichment_status.TelemetryEnrichmentStatus"
    ]
    """<p> The current status of the resource tags for telemetry feature (<code>Running</code>, <code>Stopped</code>, or <code>Impaired</code>). </p>"""
    aws_resource_explorer_managed_view_arn: NotRequired[
        "capo_observabilityadmin.types.aws_resource_explorer_managed_view_arn.AwsResourceExplorerManagedViewArn"
    ]
    """<p> The Amazon Resource Name (ARN) of the Resource Explorer managed view used for resource tags for telemetry, if the feature is enabled. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTelemetryEnrichmentStatusOutput:
    out: GetTelemetryEnrichmentStatusOutput = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_observabilityadmin.types.telemetry_enrichment_status

        out["status"] = (
            capo_observabilityadmin.types.telemetry_enrichment_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("AwsResourceExplorerManagedViewArn") is not None:
        out["aws_resource_explorer_managed_view_arn"] = data[
            "AwsResourceExplorerManagedViewArn"
        ]
    return out
