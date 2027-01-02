"""Generated from Smithy shape ``com.amazonaws.servicecatalog#LaunchPathSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.constraint_summaries
    import capo_service_catalog.types.id
    import capo_service_catalog.types.portfolio_name
    import capo_service_catalog.types.tags


class LaunchPathSummary(TypedDict, closed=True):
    id: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The identifier of the product path.</p>"""
    constraint_summaries: NotRequired[
        "capo_service_catalog.types.constraint_summaries.ConstraintSummaries"
    ]
    """<p>The constraints on the portfolio-product relationship.</p>"""
    tags: NotRequired["capo_service_catalog.types.tags.Tags"]
    """<p>The tags associated with this product path.</p>"""
    name: NotRequired["capo_service_catalog.types.portfolio_name.PortfolioName"]
    """<p>The name of the portfolio that contains the product. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LaunchPathSummary:
    out: LaunchPathSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ConstraintSummaries") is not None:
        import capo_service_catalog.types.constraint_summaries

        out["constraint_summaries"] = (
            capo_service_catalog.types.constraint_summaries._deserialize_aws_json_1_1(
                data["ConstraintSummaries"]
            )
        )
    if data.get("Tags") is not None:
        import capo_service_catalog.types.tags

        out["tags"] = capo_service_catalog.types.tags._deserialize_aws_json_1_1(
            data["Tags"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LaunchPathSummary:
    out: LaunchPathSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ConstraintSummaries") is not None:
        import capo_service_catalog.types.constraint_summaries

        out["constraint_summaries"] = (
            capo_service_catalog.types.constraint_summaries._deserialize_cbor(
                data["ConstraintSummaries"]
            )
        )
    if data.get("Tags") is not None:
        import capo_service_catalog.types.tags

        out["tags"] = capo_service_catalog.types.tags._deserialize_cbor(data["Tags"])
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
