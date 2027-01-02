"""Generated from Smithy shape ``com.amazonaws.sagemaker#ContextSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.context_arn
    import capo_sagemaker.types.context_name
    import capo_sagemaker.types.context_source
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.timestamp


class ContextSummary(TypedDict, closed=True):
    context_arn: NotRequired["capo_sagemaker.types.context_arn.ContextArn"]
    """<p>The Amazon Resource Name (ARN) of the context.</p>"""
    context_name: NotRequired["capo_sagemaker.types.context_name.ContextName"]
    """<p>The name of the context.</p>"""
    source: NotRequired["capo_sagemaker.types.context_source.ContextSource"]
    """<p>The source of the context.</p>"""
    context_type: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The type of the context.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the context was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the context was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ContextSummary:
    out: ContextSummary = {}  # type: ignore[typeddict-item]
    if data.get("ContextArn") is not None:
        out["context_arn"] = data["ContextArn"]
    if data.get("ContextName") is not None:
        out["context_name"] = data["ContextName"]
    if data.get("Source") is not None:
        import capo_sagemaker.types.context_source

        out["source"] = capo_sagemaker.types.context_source._deserialize_aws_json_1_1(
            data["Source"]
        )
    if data.get("ContextType") is not None:
        out["context_type"] = data["ContextType"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out
