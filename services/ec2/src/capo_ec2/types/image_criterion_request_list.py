"""Generated from Smithy shape ``com.amazonaws.ec2#ImageCriterionRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.image_criterion_request

ImageCriterionRequestList: TypeAlias = list[
    "capo_ec2.types.image_criterion_request.ImageCriterionRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ImageCriterionRequestList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.image_criterion_request

        capo_ec2.types.image_criterion_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
