"""Generated from Smithy shape ``com.amazonaws.lightsail#InstanceState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.integer
    import capo_lightsail.types.string


class InstanceState(TypedDict, closed=True):
    code: NotRequired["capo_lightsail.types.integer.integer"]
    """<p>The status code for the instance.</p>"""
    name: NotRequired["capo_lightsail.types.string.string"]
    """<p>The state of the instance (<code>running</code> or <code>pending</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceState:
    out: InstanceState = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
