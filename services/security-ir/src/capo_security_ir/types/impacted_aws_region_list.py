"""Generated from Smithy shape ``com.amazonaws.securityir#ImpactedAwsRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.impacted_aws_region

ImpactedAwsRegionList: TypeAlias = list[
    "capo_security_ir.types.impacted_aws_region.ImpactedAwsRegion"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ImpactedAwsRegionList) -> list:
    import capo_security_ir.types.impacted_aws_region

    out: list = []
    for item in value:
        out.append(capo_security_ir.types.impacted_aws_region._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ImpactedAwsRegionList:
    import capo_security_ir.types.impacted_aws_region

    out: ImpactedAwsRegionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_security_ir.types.impacted_aws_region._deserialize_json(item))
    return out
