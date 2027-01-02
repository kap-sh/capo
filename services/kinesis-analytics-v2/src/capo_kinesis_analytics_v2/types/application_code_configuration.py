"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ApplicationCodeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.code_content
    import capo_kinesis_analytics_v2.types.code_content_type


class ApplicationCodeConfiguration(TypedDict, closed=True):
    code_content: NotRequired[
        "capo_kinesis_analytics_v2.types.code_content.CodeContent"
    ]
    """<p>The location and type of the application code.</p>"""
    code_content_type: (
        "capo_kinesis_analytics_v2.types.code_content_type.CodeContentType"
    )
    """<p>Specifies whether the code content is in text or zip format.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationCodeConfiguration) -> dict:
    out: dict = {}
    if "code_content" in value:
        import capo_kinesis_analytics_v2.types.code_content

        out["CodeContent"] = (
            capo_kinesis_analytics_v2.types.code_content._serialize_aws_json_1_1(
                value["code_content"]
            )
        )
    import capo_kinesis_analytics_v2.types.code_content_type

    out["CodeContentType"] = (
        capo_kinesis_analytics_v2.types.code_content_type._serialize_aws_json_1_1(
            value["code_content_type"]
        )
    )
    return out
