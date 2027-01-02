"""Generated from Smithy shape ``com.amazonaws.rds#CreateOptionGroupResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.option_group


class CreateOptionGroupResult(TypedDict, closed=True):
    option_group: NotRequired["capo_rds.types.option_group.OptionGroup"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateOptionGroupResult:
    out: CreateOptionGroupResult = {}  # type: ignore[typeddict-item]
    child_option_group = el.find("OptionGroup")
    if child_option_group is not None:
        import capo_rds.types.option_group

        out["option_group"] = capo_rds.types.option_group._deserialize_query(
            child_option_group
        )
    return out


def _redact_sensitive(value: CreateOptionGroupResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "option_group" in value:
        import capo_rds.types.option_group

        out["option_group"] = capo_rds.types.option_group._redact_sensitive(
            value["option_group"]
        )
    return out
