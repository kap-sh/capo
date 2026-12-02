"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SaasCloudFormationDeploymentTemplate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.url


class SaasCloudFormationDeploymentTemplate(TypedDict, closed=True):
    template_name: "str"
    """<p>The display name of the deployment template.</p>"""
    description: NotRequired["str"]
    """<p>A description of the deployment template.</p>"""
    default_stack_name: "str"
    """<p>The default CloudFormation stack name used when deploying this template.</p>"""
    template_url: "capo_marketplace_discovery.types.url.URL"
    """<p>The URL of the CloudFormation deployment template.</p>"""
    iam_policy: "str"
    """<p>The AWS Identity and Access Management (IAM) policy that you need to deploy this template.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SaasCloudFormationDeploymentTemplate) -> dict:
    out: dict = {}
    out["templateName"] = value["template_name"]
    if "description" in value:
        out["description"] = value["description"]
    out["defaultStackName"] = value["default_stack_name"]
    out["templateUrl"] = value["template_url"]
    out["iamPolicy"] = value["iam_policy"]
    return out


def deserialize_json(data: dict) -> SaasCloudFormationDeploymentTemplate:
    out: SaasCloudFormationDeploymentTemplate = {}  # type: ignore[typeddict-item]
    if data.get("templateName") is not None:
        out["template_name"] = data["templateName"]
    else:
        out["template_name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("defaultStackName") is not None:
        out["default_stack_name"] = data["defaultStackName"]
    else:
        out["default_stack_name"] = ""
    if data.get("templateUrl") is not None:
        out["template_url"] = data["templateUrl"]
    else:
        out["template_url"] = ""
    if data.get("iamPolicy") is not None:
        out["iam_policy"] = data["iamPolicy"]
    else:
        out["iam_policy"] = ""
    return out
