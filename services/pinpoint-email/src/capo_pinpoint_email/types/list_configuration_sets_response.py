"""Generated from Smithy shape ``com.amazonaws.pinpointemail#ListConfigurationSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.configuration_set_name_list
    import capo_pinpoint_email.types.next_token


class ListConfigurationSetsResponse(TypedDict, closed=True):
    configuration_sets: NotRequired[
        "capo_pinpoint_email.types.configuration_set_name_list.ConfigurationSetNameList"
    ]
    """<p>An array that contains all of the configuration sets in your Amazon Pinpoint account in the current AWS Region.</p>"""
    next_token: NotRequired["capo_pinpoint_email.types.next_token.NextToken"]
    """<p>A token that indicates that there are additional configuration sets to list. To view additional configuration sets, issue another request to <code>ListConfigurationSets</code>, and pass this token in the <code>NextToken</code> parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationSetsResponse:
    out: ListConfigurationSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationSets") is not None:
        import capo_pinpoint_email.types.configuration_set_name_list

        out["configuration_sets"] = (
            capo_pinpoint_email.types.configuration_set_name_list._deserialize_json(
                data["ConfigurationSets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
