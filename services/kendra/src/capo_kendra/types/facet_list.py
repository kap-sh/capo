"""Generated from Smithy shape ``com.amazonaws.kendra#FacetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.facet

FacetList: TypeAlias = list["capo_kendra.types.facet.Facet"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FacetList) -> list:
    import capo_kendra.types.facet

    out: list = []
    for item in value:
        out.append(capo_kendra.types.facet._serialize_aws_json_1_1(item))
    return out
