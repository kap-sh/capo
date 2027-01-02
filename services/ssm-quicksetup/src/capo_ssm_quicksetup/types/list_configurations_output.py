"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#ListConfigurationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.configurations_list


class ListConfigurationsOutput(TypedDict, closed=True):
    configurations_list: NotRequired[
        "capo_ssm_quicksetup.types.configurations_list.ConfigurationsList"
    ]
    """<p>An array of configurations.</p>"""
    next_token: NotRequired["str"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationsOutput:
    out: ListConfigurationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationsList") is not None:
        import capo_ssm_quicksetup.types.configurations_list

        out["configurations_list"] = (
            capo_ssm_quicksetup.types.configurations_list._deserialize_json(
                data["ConfigurationsList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
