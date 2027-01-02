"""Generated from Smithy shape ``com.amazonaws.workspacesweb#AssociateDataProtectionSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn


class AssociateDataProtectionSettingsRequest(TypedDict, closed=True):
    portal_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the web portal.</p>"""
    data_protection_settings_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the data protection settings.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateDataProtectionSettingsRequest) -> dict:
    out: dict = {}
    return out
