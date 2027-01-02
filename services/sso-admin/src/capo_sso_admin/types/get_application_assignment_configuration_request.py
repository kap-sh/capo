"""Generated from Smithy shape ``com.amazonaws.ssoadmin#GetApplicationAssignmentConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.application_arn


class GetApplicationAssignmentConfigurationRequest(TypedDict, closed=True):
    application_arn: "capo_sso_admin.types.application_arn.ApplicationArn"
    """<p>Specifies the ARN of the application. For more information about ARNs, see <a href="/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces</a> in the <i>Amazon Web Services General Reference</i>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: GetApplicationAssignmentConfigurationRequest,
) -> dict:
    out: dict = {}
    out["ApplicationArn"] = value["application_arn"]
    return out
