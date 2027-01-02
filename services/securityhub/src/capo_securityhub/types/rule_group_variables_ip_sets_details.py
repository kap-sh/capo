"""Generated from Smithy shape ``com.amazonaws.securityhub#RuleGroupVariablesIpSetsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string_list


class RuleGroupVariablesIpSetsDetails(TypedDict, closed=True):
    definition: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>The list of IP addresses and ranges.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RuleGroupVariablesIpSetsDetails) -> dict:
    out: dict = {}
    if "definition" in value:
        import capo_securityhub.types.non_empty_string_list

        out["Definition"] = (
            capo_securityhub.types.non_empty_string_list._serialize_json(
                value["definition"]
            )
        )
    return out


def _deserialize_json(data: dict) -> RuleGroupVariablesIpSetsDetails:
    out: RuleGroupVariablesIpSetsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Definition") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["definition"] = (
            capo_securityhub.types.non_empty_string_list._deserialize_json(
                data["Definition"]
            )
        )
    return out
