"""Generated from Smithy shape ``com.amazonaws.wafv2#HTTPHeader``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.header_name
    import capo_wafv2.types.header_value


class HTTPHeader(TypedDict, closed=True):
    name: NotRequired["capo_wafv2.types.header_name.HeaderName"]
    """<p>The name of the HTTP header.</p>"""
    value: NotRequired["capo_wafv2.types.header_value.HeaderValue"]
    """<p>The value of the HTTP header.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HTTPHeader:
    out: HTTPHeader = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
