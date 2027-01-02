"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeInputSecurityGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DescribeInputSecurityGroupRequest(TypedDict, closed=True):
    input_security_group_id: "capo_medialive.types.__string.__string"
    """The id of the Input Security Group to describe"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeInputSecurityGroupRequest) -> dict:
    out: dict = {}
    return out
