"""Generated from Smithy shape ``com.amazonaws.connect#BatchAssociateAnalyticsDataSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_data_association_results
    import capo_connect.types.error_results


class BatchAssociateAnalyticsDataSetResponse(TypedDict, closed=True):
    created: NotRequired[
        "capo_connect.types.analytics_data_association_results.AnalyticsDataAssociationResults"
    ]
    """<p>Information about associations that are successfully created: <code>DataSetId</code>, <code>TargetAccountId</code>, <code>ResourceShareId</code>, <code>ResourceShareArn</code>. </p>"""
    errors: NotRequired["capo_connect.types.error_results.ErrorResults"]
    """<p>A list of errors for datasets that aren't successfully associated with the target account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchAssociateAnalyticsDataSetResponse:
    out: BatchAssociateAnalyticsDataSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("Created") is not None:
        import capo_connect.types.analytics_data_association_results

        out["created"] = (
            capo_connect.types.analytics_data_association_results._deserialize_json(
                data["Created"]
            )
        )
    if data.get("Errors") is not None:
        import capo_connect.types.error_results

        out["errors"] = capo_connect.types.error_results._deserialize_json(
            data["Errors"]
        )
    return out
