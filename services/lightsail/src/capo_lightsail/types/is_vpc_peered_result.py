"""Generated from Smithy shape ``com.amazonaws.lightsail#IsVpcPeeredResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.boolean


class IsVpcPeeredResult(TypedDict, closed=True):
    is_peered: NotRequired["capo_lightsail.types.boolean.boolean"]
    """<p>Returns <code>true</code> if the Lightsail VPC is peered; otherwise, <code>false</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IsVpcPeeredResult:
    out: IsVpcPeeredResult = {}  # type: ignore[typeddict-item]
    if data.get("isPeered") is not None:
        out["is_peered"] = data["isPeered"]
    return out
