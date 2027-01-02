"""Generated from Smithy shape ``com.amazonaws.sagemaker#HumanLoopRequestSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.aws_managed_human_loop_request_source


class HumanLoopRequestSource(TypedDict, closed=True):
    aws_managed_human_loop_request_source: NotRequired[
        "capo_sagemaker.types.aws_managed_human_loop_request_source.AwsManagedHumanLoopRequestSource"
    ]
    """<p>Specifies whether Amazon Rekognition or Amazon Textract are used as the integration source. The default field settings and JSON parsing rules are different based on the integration source. Valid values:</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HumanLoopRequestSource) -> dict:
    out: dict = {}
    if "aws_managed_human_loop_request_source" in value:
        import capo_sagemaker.types.aws_managed_human_loop_request_source

        out["AwsManagedHumanLoopRequestSource"] = (
            capo_sagemaker.types.aws_managed_human_loop_request_source._serialize_aws_json_1_1(
                value["aws_managed_human_loop_request_source"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> HumanLoopRequestSource:
    out: HumanLoopRequestSource = {}  # type: ignore[typeddict-item]
    if data.get("AwsManagedHumanLoopRequestSource") is not None:
        import capo_sagemaker.types.aws_managed_human_loop_request_source

        out["aws_managed_human_loop_request_source"] = (
            capo_sagemaker.types.aws_managed_human_loop_request_source._deserialize_aws_json_1_1(
                data["AwsManagedHumanLoopRequestSource"]
            )
        )
    return out
