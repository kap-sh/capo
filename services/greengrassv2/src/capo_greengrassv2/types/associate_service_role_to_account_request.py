"""Generated from Smithy shape ``com.amazonaws.greengrassv2#AssociateServiceRoleToAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.string


class AssociateServiceRoleToAccountRequest(TypedDict, closed=True):
    role_arn: "capo_greengrassv2.types.string.String"
    """<p>The Amazon Resource Name (ARN) of the service role to associate with IoT Greengrass for your Amazon Web Services account in this Amazon Web Services Region.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateServiceRoleToAccountRequest) -> dict:
    out: dict = {}
    out["RoleArn"] = value["role_arn"]
    return out
