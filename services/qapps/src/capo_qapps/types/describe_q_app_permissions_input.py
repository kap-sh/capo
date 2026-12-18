"""Generated from Smithy shape ``com.amazonaws.qapps#DescribeQAppPermissionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.instance_id
    import capo_qapps.types.uuid


class DescribeQAppPermissionsInput(TypedDict, closed=True):
    instance_id: "capo_qapps.types.instance_id.InstanceId"
    """<p>The unique identifier of the Amazon Q Business application environment instance.</p>"""
    app_id: "capo_qapps.types.uuid.UUID"
    """<p>The unique identifier of the Amazon Q App for which to retrieve permissions.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeQAppPermissionsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeQAppPermissionsInput:
    out: DescribeQAppPermissionsInput = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    return out
