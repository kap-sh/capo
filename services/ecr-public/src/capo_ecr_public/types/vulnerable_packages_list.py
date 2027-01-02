"""Generated from Smithy shape ``com.amazonaws.ecrpublic#VulnerablePackagesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.vulnerable_package

VulnerablePackagesList: TypeAlias = list[
    "capo_ecr_public.types.vulnerable_package.VulnerablePackage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> VulnerablePackagesList:
    import capo_ecr_public.types.vulnerable_package

    out: VulnerablePackagesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.vulnerable_package._deserialize_aws_json_1_1(item)
        )
    return out
