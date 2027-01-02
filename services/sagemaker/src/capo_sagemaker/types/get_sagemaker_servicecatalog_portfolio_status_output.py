"""Generated from Smithy shape ``com.amazonaws.sagemaker#GetSagemakerServicecatalogPortfolioStatusOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.sagemaker_servicecatalog_status


class GetSagemakerServicecatalogPortfolioStatusOutput(TypedDict, closed=True):
    status: NotRequired[
        "capo_sagemaker.types.sagemaker_servicecatalog_status.SagemakerServicecatalogStatus"
    ]
    """<p>Whether Service Catalog is enabled or disabled in SageMaker.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetSagemakerServicecatalogPortfolioStatusOutput:
    out: GetSagemakerServicecatalogPortfolioStatusOutput = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.sagemaker_servicecatalog_status

        out["status"] = (
            capo_sagemaker.types.sagemaker_servicecatalog_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out
