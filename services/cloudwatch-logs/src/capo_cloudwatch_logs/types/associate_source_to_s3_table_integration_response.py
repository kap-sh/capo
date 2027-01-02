"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#AssociateSourceToS3TableIntegrationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.s3_table_integration_source_identifier


class AssociateSourceToS3TableIntegrationResponse(TypedDict, closed=True):
    identifier: NotRequired[
        "capo_cloudwatch_logs.types.s3_table_integration_source_identifier.S3TableIntegrationSourceIdentifier"
    ]
    """<p>The unique identifier for the association between the data source and S3 Table Integration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> AssociateSourceToS3TableIntegrationResponse:
    out: AssociateSourceToS3TableIntegrationResponse = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    return out
