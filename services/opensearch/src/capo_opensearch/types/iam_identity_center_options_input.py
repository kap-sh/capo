"""Generated from Smithy shape ``com.amazonaws.opensearch#IamIdentityCenterOptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.arn
    import capo_opensearch.types.boolean
    import capo_opensearch.types.role_arn


class IamIdentityCenterOptionsInput(TypedDict, closed=True):
    enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Specifies whether IAM Identity Center is enabled or disabled.</p>"""
    iam_identity_center_instance_arn: NotRequired["capo_opensearch.types.arn.ARN"]
    iam_role_for_identity_center_application_arn: NotRequired[
        "capo_opensearch.types.role_arn.RoleArn"
    ]
    """<p>The ARN of the IAM role associated with the IAM Identity Center application.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IamIdentityCenterOptionsInput) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    if "iam_identity_center_instance_arn" in value:
        out["iamIdentityCenterInstanceArn"] = value["iam_identity_center_instance_arn"]
    if "iam_role_for_identity_center_application_arn" in value:
        out["iamRoleForIdentityCenterApplicationArn"] = value[
            "iam_role_for_identity_center_application_arn"
        ]
    return out
