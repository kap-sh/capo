"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#DescribeAppInstanceAdminRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.chime_arn


class DescribeAppInstanceAdminRequest(TypedDict, closed=True):
    app_instance_admin_arn: "capo_chime_sdk_identity.types.chime_arn.ChimeArn"
    """<p>The ARN of the <code>AppInstanceAdmin</code>.</p>"""
    app_instance_arn: "capo_chime_sdk_identity.types.chime_arn.ChimeArn"
    """<p>The ARN of the <code>AppInstance</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAppInstanceAdminRequest) -> dict:
    out: dict = {}
    return out
