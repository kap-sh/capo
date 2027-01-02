"""Generated from Smithy shape ``com.amazonaws.inspector#DescribeRulesPackagesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.batch_describe_arn_list
    import capo_inspector.types.locale


class DescribeRulesPackagesRequest(TypedDict, closed=True):
    rules_package_arns: (
        "capo_inspector.types.batch_describe_arn_list.BatchDescribeArnList"
    )
    """<p>The ARN that specifies the rules package that you want to describe.</p>"""
    locale: NotRequired["capo_inspector.types.locale.Locale"]
    """<p>The locale that you want to translate a rules package description into.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeRulesPackagesRequest) -> dict:
    out: dict = {}
    import capo_inspector.types.batch_describe_arn_list

    out["rulesPackageArns"] = (
        capo_inspector.types.batch_describe_arn_list._serialize_aws_json_1_1(
            value["rules_package_arns"]
        )
    )
    if "locale" in value:
        import capo_inspector.types.locale

        out["locale"] = capo_inspector.types.locale._serialize_aws_json_1_1(
            value["locale"]
        )
    return out
