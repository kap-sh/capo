"""Generated from Smithy shape ``com.amazonaws.cloudwatch#GetDashboardInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.dashboard_name


class GetDashboardInput(TypedDict, closed=True):
    dashboard_name: NotRequired["capo_cloudwatch.types.dashboard_name.DashboardName"]
    """<p>The name of the dashboard to be described.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetDashboardInput) -> dict:
    out: dict = {}
    if "dashboard_name" in value:
        out["DashboardName"] = value["dashboard_name"]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetDashboardInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dashboard_name" in value:
        pairs.append((f"{key_prefix}DashboardName", str(value["dashboard_name"])))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetDashboardInput) -> dict:
    out: dict = {}
    if "dashboard_name" in value:
        out["DashboardName"] = value["dashboard_name"]
    return out
