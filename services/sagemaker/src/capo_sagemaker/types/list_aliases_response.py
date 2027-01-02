"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAliasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sage_maker_image_version_aliases


class ListAliasesResponse(TypedDict, closed=True):
    sage_maker_image_version_aliases: NotRequired[
        "capo_sagemaker.types.sage_maker_image_version_aliases.SageMakerImageVersionAliases"
    ]
    """<p>A list of SageMaker AI image version aliases.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of aliases, if more aliases exist.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAliasesResponse:
    out: ListAliasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("SageMakerImageVersionAliases") is not None:
        import capo_sagemaker.types.sage_maker_image_version_aliases

        out["sage_maker_image_version_aliases"] = (
            capo_sagemaker.types.sage_maker_image_version_aliases._deserialize_aws_json_1_1(
                data["SageMakerImageVersionAliases"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
