"""Generated from Smithy shape ``com.amazonaws.inspector#RulesPackageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.rules_package

RulesPackageList: TypeAlias = list["capo_inspector.types.rules_package.RulesPackage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RulesPackageList:
    import capo_inspector.types.rules_package

    out: RulesPackageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector.types.rules_package._deserialize_aws_json_1_1(item))
    return out
