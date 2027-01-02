"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ListConstraintsForPortfolioOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.constraint_details
    import capo_service_catalog.types.page_token


class ListConstraintsForPortfolioOutput(TypedDict, closed=True):
    constraint_details: NotRequired[
        "capo_service_catalog.types.constraint_details.ConstraintDetails"
    ]
    """<p>Information about the constraints.</p>"""
    next_page_token: NotRequired["capo_service_catalog.types.page_token.PageToken"]
    """<p>The page token to use to retrieve the next set of results. If there are no additional results, this value is null.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListConstraintsForPortfolioOutput:
    out: ListConstraintsForPortfolioOutput = {}  # type: ignore[typeddict-item]
    if data.get("ConstraintDetails") is not None:
        import capo_service_catalog.types.constraint_details

        out["constraint_details"] = (
            capo_service_catalog.types.constraint_details._deserialize_aws_json_1_1(
                data["ConstraintDetails"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListConstraintsForPortfolioOutput:
    out: ListConstraintsForPortfolioOutput = {}  # type: ignore[typeddict-item]
    if data.get("ConstraintDetails") is not None:
        import capo_service_catalog.types.constraint_details

        out["constraint_details"] = (
            capo_service_catalog.types.constraint_details._deserialize_cbor(
                data["ConstraintDetails"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
