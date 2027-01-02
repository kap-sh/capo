"""Generated from Smithy shape ``com.amazonaws.athena#IdentityCenterConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.boxed_boolean
    import capo_athena.types.identity_center_instance_arn


class IdentityCenterConfiguration(TypedDict, closed=True):
    enable_identity_center: NotRequired["capo_athena.types.boxed_boolean.BoxedBoolean"]
    """<p>Specifies whether the workgroup is IAM Identity Center supported.</p>"""
    identity_center_instance_arn: NotRequired[
        "capo_athena.types.identity_center_instance_arn.IdentityCenterInstanceArn"
    ]
    """<p>The IAM Identity Center instance ARN that the workgroup associates to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IdentityCenterConfiguration) -> dict:
    out: dict = {}
    if "enable_identity_center" in value:
        out["EnableIdentityCenter"] = value["enable_identity_center"]
    if "identity_center_instance_arn" in value:
        out["IdentityCenterInstanceArn"] = value["identity_center_instance_arn"]
    return out


def _deserialize_json(data: dict) -> IdentityCenterConfiguration:
    out: IdentityCenterConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EnableIdentityCenter") is not None:
        out["enable_identity_center"] = data["EnableIdentityCenter"]
    if data.get("IdentityCenterInstanceArn") is not None:
        out["identity_center_instance_arn"] = data["IdentityCenterInstanceArn"]
    return out
