"""Generated from Smithy shape ``com.amazonaws.vpclattice#DeleteTargetGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.target_group_identifier


class DeleteTargetGroupRequest(TypedDict, closed=True):
    target_group_identifier: (
        "capo_vpc_lattice.types.target_group_identifier.TargetGroupIdentifier"
    )
    """<p>The ID or ARN of the target group.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteTargetGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteTargetGroupRequest:
    out: DeleteTargetGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("targetGroupIdentifier") is not None:
        out["target_group_identifier"] = data["targetGroupIdentifier"]
    else:
        out["target_group_identifier"] = ""
    return out
