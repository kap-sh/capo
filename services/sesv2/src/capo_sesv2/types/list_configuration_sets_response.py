"""Generated from Smithy shape ``com.amazonaws.sesv2#ListConfigurationSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.configuration_set_name_list
    import capo_sesv2.types.next_token


class ListConfigurationSetsResponse(TypedDict, closed=True):
    configuration_sets: NotRequired[
        "capo_sesv2.types.configuration_set_name_list.ConfigurationSetNameList"
    ]
    """<p>An array that contains all of the configuration sets in your Amazon SES account in the current Amazon Web Services Region.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A token that indicates that there are additional configuration sets to list. To view additional configuration sets, issue another request to <code>ListConfigurationSets</code>, and pass this token in the <code>NextToken</code> parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationSetsResponse:
    out: ListConfigurationSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationSets") is not None:
        import capo_sesv2.types.configuration_set_name_list

        out["configuration_sets"] = (
            capo_sesv2.types.configuration_set_name_list._deserialize_json(
                data["ConfigurationSets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
