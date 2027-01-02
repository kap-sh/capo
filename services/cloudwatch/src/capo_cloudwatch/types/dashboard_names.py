"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DashboardNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch.types.dashboard_name

DashboardNames: TypeAlias = list["capo_cloudwatch.types.dashboard_name.DashboardName"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DashboardNames) -> list:
    return list(value)


# --- awsQuery ser/de ---
def _serialize_query(
    value: DashboardNames, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: DashboardNames, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DashboardNames) -> list:
    return list(value)
