"""Generated from Smithy shape ``com.amazonaws.kendra#FacetResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.facet_result

FacetResultList: TypeAlias = list["capo_kendra.types.facet_result.FacetResult"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FacetResultList:
    import capo_kendra.types.facet_result

    out: FacetResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.facet_result._deserialize_aws_json_1_1(item))
    return out
