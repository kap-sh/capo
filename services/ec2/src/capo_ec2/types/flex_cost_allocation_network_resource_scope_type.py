"""Generated from Smithy shape ``com.amazonaws.ec2#FlexCostAllocationNetworkResourceScopeType``."""

from typing import Literal, TypeAlias

"""<p>The type of scope used for a scope-based policy association. Valid values are <code>account</code>, <code>vpc</code>, and <code>subnet</code>.</p>"""
FlexCostAllocationNetworkResourceScopeType: TypeAlias = Literal[
    "account",
    "vpc",
    "subnet",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FlexCostAllocationNetworkResourceScopeType) -> str:
    return value


def _serialize_ec2_query(
    value: FlexCostAllocationNetworkResourceScopeType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
