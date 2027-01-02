"""Generated from Smithy shape ``com.amazonaws.inspector#DescribeFindingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.batch_describe_arn_list
    import capo_inspector.types.locale


class DescribeFindingsRequest(TypedDict, closed=True):
    finding_arns: "capo_inspector.types.batch_describe_arn_list.BatchDescribeArnList"
    """<p>The ARN that specifies the finding that you want to describe.</p>"""
    locale: NotRequired["capo_inspector.types.locale.Locale"]
    """<p>The locale into which you want to translate a finding description, recommendation, and the short description that identifies the finding.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeFindingsRequest) -> dict:
    out: dict = {}
    import capo_inspector.types.batch_describe_arn_list

    out["findingArns"] = (
        capo_inspector.types.batch_describe_arn_list._serialize_aws_json_1_1(
            value["finding_arns"]
        )
    )
    if "locale" in value:
        import capo_inspector.types.locale

        out["locale"] = capo_inspector.types.locale._serialize_aws_json_1_1(
            value["locale"]
        )
    return out
