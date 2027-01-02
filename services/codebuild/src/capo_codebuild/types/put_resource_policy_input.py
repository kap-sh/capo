"""Generated from Smithy shape ``com.amazonaws.codebuild#PutResourcePolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.non_empty_string


class PutResourcePolicyInput(TypedDict, closed=True):
    policy: "capo_codebuild.types.non_empty_string.NonEmptyString"
    """<p> A JSON-formatted resource policy. For more information, see <a href="https://docs.aws.amazon.com/codebuild/latest/userguide/project-sharing.html#project-sharing-share">Sharing a Project</a> and <a href="https://docs.aws.amazon.com/codebuild/latest/userguide/report-groups-sharing.html#report-groups-sharing-share">Sharing a Report Group</a> in the <i>CodeBuild User Guide</i>. </p>"""
    resource_arn: "capo_codebuild.types.non_empty_string.NonEmptyString"
    """<p> The ARN of the <code>Project</code> or <code>ReportGroup</code> resource you want to associate with a resource policy. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutResourcePolicyInput) -> dict:
    out: dict = {}
    out["policy"] = value["policy"]
    out["resourceArn"] = value["resource_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutResourcePolicyInput) -> dict:
    out: dict = {}
    out["policy"] = value["policy"]
    out["resourceArn"] = value["resource_arn"]
    return out
