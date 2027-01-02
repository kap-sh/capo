"""Generated from Smithy shape ``com.amazonaws.connect#ListAttachedFilesConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.attached_files_configuration_summary_list
    import capo_connect.types.next_token


class ListAttachedFilesConfigurationsResponse(TypedDict, closed=True):
    attached_files_configurations: NotRequired[
        "capo_connect.types.attached_files_configuration_summary_list.AttachedFilesConfigurationSummaryList"
    ]
    """<p>Information about the attached files configurations.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAttachedFilesConfigurationsResponse:
    out: ListAttachedFilesConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AttachedFilesConfigurations") is not None:
        import capo_connect.types.attached_files_configuration_summary_list

        out["attached_files_configurations"] = (
            capo_connect.types.attached_files_configuration_summary_list._deserialize_json(
                data["AttachedFilesConfigurations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
