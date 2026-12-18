"""Generated from Smithy shape ``com.amazonaws.omics#GetRunGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.run_group_id


class GetRunGroupRequest(TypedDict, closed=True):
    id: "capo_omics.types.run_group_id.RunGroupId"
    """<p>The group's ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRunGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRunGroupRequest:
    out: GetRunGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
