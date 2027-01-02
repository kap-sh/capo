"""Generated from Smithy shape ``com.amazonaws.ssm#UpdateOpsMetadataResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.ops_metadata_arn


class UpdateOpsMetadataResult(TypedDict, closed=True):
    ops_metadata_arn: NotRequired["capo_ssm.types.ops_metadata_arn.OpsMetadataArn"]
    """<p>The Amazon Resource Name (ARN) of the OpsMetadata Object that was updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateOpsMetadataResult:
    out: UpdateOpsMetadataResult = {}  # type: ignore[typeddict-item]
    if data.get("OpsMetadataArn") is not None:
        out["ops_metadata_arn"] = data["OpsMetadataArn"]
    return out
