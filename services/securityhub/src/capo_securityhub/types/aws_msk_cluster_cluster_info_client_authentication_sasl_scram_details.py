"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsMskClusterClusterInfoClientAuthenticationSaslScramDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean


class AwsMskClusterClusterInfoClientAuthenticationSaslScramDetails(
    TypedDict, closed=True
):
    enabled: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p> Indicates whether SASL/SCRAM authentication is enabled or not.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsMskClusterClusterInfoClientAuthenticationSaslScramDetails,
) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsMskClusterClusterInfoClientAuthenticationSaslScramDetails:
    out: AwsMskClusterClusterInfoClientAuthenticationSaslScramDetails = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    return out
