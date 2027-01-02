"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#ListTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.next_token
    import capo_pca_connector_ad.types.template_list


class ListTemplatesResponse(TypedDict, closed=True):
    templates: NotRequired["capo_pca_connector_ad.types.template_list.TemplateList"]
    """<p>Custom configuration templates used when issuing a certificate. </p>"""
    next_token: NotRequired["capo_pca_connector_ad.types.next_token.NextToken"]
    """<p>Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the <code>NextToken</code> parameter from the response you just received.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTemplatesResponse:
    out: ListTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Templates") is not None:
        import capo_pca_connector_ad.types.template_list

        out["templates"] = capo_pca_connector_ad.types.template_list._deserialize_json(
            data["Templates"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
