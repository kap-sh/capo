"""Generated from Smithy shape ``com.amazonaws.sagemaker#RetentionPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.retention_type


class RetentionPolicy(TypedDict, closed=True):
    home_efs_file_system: NotRequired[
        "capo_sagemaker.types.retention_type.RetentionType"
    ]
    """<p>The default is <code>Retain</code>, which specifies to keep the data stored on the Amazon EFS volume.</p> <p>Specify <code>Delete</code> to delete the data stored on the Amazon EFS volume.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RetentionPolicy) -> dict:
    out: dict = {}
    if "home_efs_file_system" in value:
        import capo_sagemaker.types.retention_type

        out["HomeEfsFileSystem"] = (
            capo_sagemaker.types.retention_type._serialize_aws_json_1_1(
                value["home_efs_file_system"]
            )
        )
    return out
