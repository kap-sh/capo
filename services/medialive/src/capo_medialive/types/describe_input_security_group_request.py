"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeInputSecurityGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DescribeInputSecurityGroupRequest(TypedDict, closed=True):
    input_security_group_id: "capo_medialive.types.__string.__string"
    """The id of the Input Security Group to describe"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeInputSecurityGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeInputSecurityGroupRequest:
    out: DescribeInputSecurityGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("InputSecurityGroupId") is not None:
        out["input_security_group_id"] = data["InputSecurityGroupId"]
    else:
        out["input_security_group_id"] = ""
    return out
