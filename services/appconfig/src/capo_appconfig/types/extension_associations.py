"""Generated from Smithy shape ``com.amazonaws.appconfig#ExtensionAssociations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.extension_association_summaries
    import capo_appconfig.types.next_token


class ExtensionAssociations(TypedDict, closed=True):
    items: NotRequired[
        "capo_appconfig.types.extension_association_summaries.ExtensionAssociationSummaries"
    ]
    """<p>The list of extension associations. Each item represents an extension association to an application, environment, or configuration profile. </p>"""
    next_token: NotRequired["capo_appconfig.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExtensionAssociations:
    out: ExtensionAssociations = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_appconfig.types.extension_association_summaries

        out["items"] = (
            capo_appconfig.types.extension_association_summaries._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
