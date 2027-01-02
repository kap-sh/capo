"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#CodeContentDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.code_md5
    import capo_kinesis_analytics_v2.types.code_size
    import capo_kinesis_analytics_v2.types.s3_application_code_location_description
    import capo_kinesis_analytics_v2.types.text_content


class CodeContentDescription(TypedDict, closed=True):
    text_content: NotRequired[
        "capo_kinesis_analytics_v2.types.text_content.TextContent"
    ]
    """<p>The text-format code</p>"""
    code_md5: NotRequired["capo_kinesis_analytics_v2.types.code_md5.CodeMD5"]
    """<p>The checksum that can be used to validate zip-format code.</p>"""
    code_size: NotRequired["capo_kinesis_analytics_v2.types.code_size.CodeSize"]
    """<p>The size in bytes of the application code. Can be used to validate zip-format code.</p>"""
    s3_application_code_location_description: NotRequired[
        "capo_kinesis_analytics_v2.types.s3_application_code_location_description.S3ApplicationCodeLocationDescription"
    ]
    """<p>The S3 bucket Amazon Resource Name (ARN), file key, and object version of the application code stored in Amazon S3.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CodeContentDescription:
    out: CodeContentDescription = {}  # type: ignore[typeddict-item]
    if data.get("TextContent") is not None:
        out["text_content"] = data["TextContent"]
    if data.get("CodeMD5") is not None:
        out["code_md5"] = data["CodeMD5"]
    if data.get("CodeSize") is not None:
        out["code_size"] = data["CodeSize"]
    if data.get("S3ApplicationCodeLocationDescription") is not None:
        import capo_kinesis_analytics_v2.types.s3_application_code_location_description

        out["s3_application_code_location_description"] = (
            capo_kinesis_analytics_v2.types.s3_application_code_location_description._deserialize_aws_json_1_1(
                data["S3ApplicationCodeLocationDescription"]
            )
        )
    return out
