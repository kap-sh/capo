"""Generated from Smithy shape ``com.amazonaws.ec2#AthenaIntegrationsSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.athena_integration

AthenaIntegrationsSet: TypeAlias = list[
    "capo_ec2.types.athena_integration.AthenaIntegration"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AthenaIntegrationsSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.athena_integration

        capo_ec2.types.athena_integration._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
