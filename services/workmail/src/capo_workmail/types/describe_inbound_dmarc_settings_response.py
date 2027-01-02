"""Generated from Smithy shape ``com.amazonaws.workmail#DescribeInboundDmarcSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.boolean


class DescribeInboundDmarcSettingsResponse(TypedDict, closed=True):
    enforced: "capo_workmail.types.boolean.Boolean"
    """<p>Lists the enforcement setting of the applied policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeInboundDmarcSettingsResponse:
    out: DescribeInboundDmarcSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Enforced") is not None:
        out["enforced"] = data["Enforced"]
    else:
        out["enforced"] = False
    return out
