"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomationruntime#SyncInputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation_runtime.types.s3_uri


class SyncInputConfiguration(TypedDict, closed=True):
    bytes: NotRequired["bytes"]
    """Input data as bytes"""
    s3_uri: NotRequired["capo_bedrock_data_automation_runtime.types.s3_uri.S3Uri"]
    """S3 URI of the input data"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SyncInputConfiguration) -> dict:
    out: dict = {}
    if "bytes" in value:
        import capo_bedrock_data_automation_runtime.types._prelude.blob

        out["bytes"] = (
            capo_bedrock_data_automation_runtime.types._prelude.blob._serialize_aws_json_1_1(
                value["bytes"]
            )
        )
    if "s3_uri" in value:
        out["s3Uri"] = value["s3_uri"]
    return out
