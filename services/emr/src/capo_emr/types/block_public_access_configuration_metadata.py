"""Generated from Smithy shape ``com.amazonaws.emr#BlockPublicAccessConfigurationMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.arn_type
    import capo_emr.types.date


class BlockPublicAccessConfigurationMetadata(TypedDict, closed=True):
    creation_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time that the configuration was created.</p>"""
    created_by_arn: NotRequired["capo_emr.types.arn_type.ArnType"]
    """<p>The Amazon Resource Name that created or last modified the configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BlockPublicAccessConfigurationMetadata:
    out: BlockPublicAccessConfigurationMetadata = {}  # type: ignore[typeddict-item]
    if data.get("CreationDateTime") is not None:
        import capo_emr.types.date

        out["creation_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["CreationDateTime"]
        )
    if data.get("CreatedByArn") is not None:
        out["created_by_arn"] = data["CreatedByArn"]
    return out
