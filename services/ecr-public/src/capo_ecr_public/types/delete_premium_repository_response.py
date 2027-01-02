"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DeletePremiumRepositoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.premium_repository


class DeletePremiumRepositoryResponse(TypedDict, closed=True):
    premium_repository: NotRequired[
        "capo_ecr_public.types.premium_repository.PremiumRepository"
    ]
    """<p>The premium repository that was deleted. Only the <code>registryId</code>, <code>repositoryName</code>, <code>repositoryArn</code>, <code>repositoryUri</code>, and <code>createdAt</code> fields are returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeletePremiumRepositoryResponse:
    out: DeletePremiumRepositoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("premiumRepository") is not None:
        import capo_ecr_public.types.premium_repository

        out["premium_repository"] = (
            capo_ecr_public.types.premium_repository._deserialize_aws_json_1_1(
                data["premiumRepository"]
            )
        )
    return out
