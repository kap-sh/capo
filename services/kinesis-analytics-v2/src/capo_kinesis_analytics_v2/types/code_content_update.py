"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#CodeContentUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.s3_content_location_update
    import capo_kinesis_analytics_v2.types.text_content
    import capo_kinesis_analytics_v2.types.zip_file_content


class CodeContentUpdate(TypedDict, closed=True):
    text_content_update: NotRequired[
        "capo_kinesis_analytics_v2.types.text_content.TextContent"
    ]
    """<p>Describes an update to the text code for an application.</p>"""
    zip_file_content_update: NotRequired[
        "capo_kinesis_analytics_v2.types.zip_file_content.ZipFileContent"
    ]
    """<p>Describes an update to the zipped code for an application.</p>"""
    s3_content_location_update: NotRequired[
        "capo_kinesis_analytics_v2.types.s3_content_location_update.S3ContentLocationUpdate"
    ]
    """<p>Describes an update to the location of code for an application.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CodeContentUpdate) -> dict:
    out: dict = {}
    if "text_content_update" in value:
        out["TextContentUpdate"] = value["text_content_update"]
    if "zip_file_content_update" in value:
        import capo_kinesis_analytics_v2.types.zip_file_content

        out["ZipFileContentUpdate"] = (
            capo_kinesis_analytics_v2.types.zip_file_content._serialize_aws_json_1_1(
                value["zip_file_content_update"]
            )
        )
    if "s3_content_location_update" in value:
        import capo_kinesis_analytics_v2.types.s3_content_location_update

        out["S3ContentLocationUpdate"] = (
            capo_kinesis_analytics_v2.types.s3_content_location_update._serialize_aws_json_1_1(
                value["s3_content_location_update"]
            )
        )
    return out
