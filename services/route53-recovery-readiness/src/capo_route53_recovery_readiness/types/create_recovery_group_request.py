"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#CreateRecoveryGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of__string
    import capo_route53_recovery_readiness.types.__string
    import capo_route53_recovery_readiness.types.tags


class CreateRecoveryGroupRequest(TypedDict, closed=True):
    cells: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of__string.__listOf__string"
    ]
    """<p>A list of the cell Amazon Resource Names (ARNs) in the recovery group.</p>"""
    recovery_group_name: NotRequired[
        "capo_route53_recovery_readiness.types.__string.__string"
    ]
    """<p>The name of the recovery group to create.</p>"""
    tags: NotRequired["capo_route53_recovery_readiness.types.tags.Tags"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateRecoveryGroupRequest) -> dict:
    out: dict = {}
    if "cells" in value:
        import capo_route53_recovery_readiness.types.__list_of__string

        out["cells"] = (
            capo_route53_recovery_readiness.types.__list_of__string._serialize_json(
                value["cells"]
            )
        )
    if "recovery_group_name" in value:
        out["recoveryGroupName"] = value["recovery_group_name"]
    if "tags" in value:
        import capo_route53_recovery_readiness.types.tags

        out["tags"] = capo_route53_recovery_readiness.types.tags._serialize_json(
            value["tags"]
        )
    return out
