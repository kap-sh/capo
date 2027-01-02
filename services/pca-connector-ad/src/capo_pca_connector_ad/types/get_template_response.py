"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#GetTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.template


class GetTemplateResponse(TypedDict, closed=True):
    template: NotRequired["capo_pca_connector_ad.types.template.Template"]
    """<p>A certificate template that the connector uses to issue certificates from a private CA.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTemplateResponse:
    out: GetTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("Template") is not None:
        import capo_pca_connector_ad.types.template

        out["template"] = capo_pca_connector_ad.types.template._deserialize_json(
            data["Template"]
        )
    return out
