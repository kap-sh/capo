"""Generated from Smithy shape ``com.amazonaws.ec2#ElasticGpuSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.elastic_gpu_specification

ElasticGpuSpecificationList: TypeAlias = list[
    "capo_ec2.types.elastic_gpu_specification.ElasticGpuSpecification"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ElasticGpuSpecificationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.elastic_gpu_specification

        capo_ec2.types.elastic_gpu_specification._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
