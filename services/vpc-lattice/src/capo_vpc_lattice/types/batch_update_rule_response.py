"""Generated from Smithy shape ``com.amazonaws.vpclattice#BatchUpdateRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.rule_update_failure_list
    import capo_vpc_lattice.types.rule_update_success_list


class BatchUpdateRuleResponse(TypedDict, closed=True):
    successful: NotRequired[
        "capo_vpc_lattice.types.rule_update_success_list.RuleUpdateSuccessList"
    ]
    """<p>The rules that were successfully updated.</p>"""
    unsuccessful: NotRequired[
        "capo_vpc_lattice.types.rule_update_failure_list.RuleUpdateFailureList"
    ]
    """<p>The rules that the operation couldn't update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchUpdateRuleResponse:
    out: BatchUpdateRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("successful") is not None:
        import capo_vpc_lattice.types.rule_update_success_list

        out["successful"] = (
            capo_vpc_lattice.types.rule_update_success_list._deserialize_json(
                data["successful"]
            )
        )
    if data.get("unsuccessful") is not None:
        import capo_vpc_lattice.types.rule_update_failure_list

        out["unsuccessful"] = (
            capo_vpc_lattice.types.rule_update_failure_list._deserialize_json(
                data["unsuccessful"]
            )
        )
    return out
