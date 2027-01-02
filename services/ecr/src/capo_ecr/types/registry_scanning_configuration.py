"""Generated from Smithy shape ``com.amazonaws.ecr#RegistryScanningConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.registry_scanning_rule_list
    import capo_ecr.types.scan_type


class RegistryScanningConfiguration(TypedDict, closed=True):
    scan_type: NotRequired["capo_ecr.types.scan_type.ScanType"]
    """<p>The type of scanning configured for the registry.</p>"""
    rules: NotRequired[
        "capo_ecr.types.registry_scanning_rule_list.RegistryScanningRuleList"
    ]
    """<p>The scanning rules associated with the registry.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegistryScanningConfiguration:
    out: RegistryScanningConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("scanType") is not None:
        import capo_ecr.types.scan_type

        out["scan_type"] = capo_ecr.types.scan_type._deserialize_aws_json_1_1(
            data["scanType"]
        )
    if data.get("rules") is not None:
        import capo_ecr.types.registry_scanning_rule_list

        out["rules"] = (
            capo_ecr.types.registry_scanning_rule_list._deserialize_aws_json_1_1(
                data["rules"]
            )
        )
    return out
