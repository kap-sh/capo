"""Generated from Smithy shape ``com.amazonaws.iotsecuretunneling#TunnelSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsecuretunneling.types.tunnel_summary

TunnelSummaryList: TypeAlias = list[
    "capo_iotsecuretunneling.types.tunnel_summary.TunnelSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TunnelSummaryList:
    import capo_iotsecuretunneling.types.tunnel_summary

    out: TunnelSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsecuretunneling.types.tunnel_summary._deserialize_aws_json_1_1(item)
        )
    return out
