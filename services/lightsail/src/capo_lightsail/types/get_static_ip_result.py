"""Generated from Smithy shape ``com.amazonaws.lightsail#GetStaticIpResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.static_ip


class GetStaticIpResult(TypedDict, closed=True):
    static_ip: NotRequired["capo_lightsail.types.static_ip.StaticIp"]
    """<p>An array of key-value pairs containing information about the requested static IP.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetStaticIpResult:
    out: GetStaticIpResult = {}  # type: ignore[typeddict-item]
    if data.get("staticIp") is not None:
        import capo_lightsail.types.static_ip

        out["static_ip"] = capo_lightsail.types.static_ip._deserialize_aws_json_1_1(
            data["staticIp"]
        )
    return out
