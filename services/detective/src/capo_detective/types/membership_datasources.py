"""Generated from Smithy shape ``com.amazonaws.detective#MembershipDatasources``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.account_id
    import capo_detective.types.datasource_package_ingest_history
    import capo_detective.types.graph_arn


class MembershipDatasources(TypedDict, closed=True):
    account_id: NotRequired["capo_detective.types.account_id.AccountId"]
    """<p>The account identifier of the Amazon Web Services account.</p>"""
    graph_arn: NotRequired["capo_detective.types.graph_arn.GraphArn"]
    """<p>The ARN of the organization behavior graph.</p>"""
    datasource_package_ingest_history: NotRequired[
        "capo_detective.types.datasource_package_ingest_history.DatasourcePackageIngestHistory"
    ]
    """<p>Details on when a data source package was added to a behavior graph.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MembershipDatasources:
    out: MembershipDatasources = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("GraphArn") is not None:
        out["graph_arn"] = data["GraphArn"]
    if data.get("DatasourcePackageIngestHistory") is not None:
        import capo_detective.types.datasource_package_ingest_history

        out["datasource_package_ingest_history"] = (
            capo_detective.types.datasource_package_ingest_history._deserialize_json(
                data["DatasourcePackageIngestHistory"]
            )
        )
    return out
