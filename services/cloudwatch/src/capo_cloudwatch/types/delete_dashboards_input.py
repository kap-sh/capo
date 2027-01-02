"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DeleteDashboardsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.dashboard_names


class DeleteDashboardsInput(TypedDict, closed=True):
    dashboard_names: NotRequired["capo_cloudwatch.types.dashboard_names.DashboardNames"]
    """<p>The dashboards to be deleted. This parameter is required.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteDashboardsInput) -> dict:
    out: dict = {}
    if "dashboard_names" in value:
        import capo_cloudwatch.types.dashboard_names

        out["DashboardNames"] = (
            capo_cloudwatch.types.dashboard_names._serialize_aws_json_1_0(
                value["dashboard_names"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteDashboardsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dashboard_names" in value:
        import capo_cloudwatch.types.dashboard_names

        capo_cloudwatch.types.dashboard_names._serialize_query(
            value["dashboard_names"], pairs, f"{key_prefix}DashboardNames"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteDashboardsInput) -> dict:
    out: dict = {}
    if "dashboard_names" in value:
        import capo_cloudwatch.types.dashboard_names

        out["DashboardNames"] = capo_cloudwatch.types.dashboard_names._serialize_cbor(
            value["dashboard_names"]
        )
    return out
