"""Generated from Smithy shape ``com.amazonaws.iot#ListCertificateProvidersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_providers
    import capo_iot.types.marker


class ListCertificateProvidersResponse(TypedDict, closed=True):
    certificate_providers: NotRequired[
        "capo_iot.types.certificate_providers.CertificateProviders"
    ]
    """<p>The list of certificate providers in your Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_iot.types.marker.Marker"]
    """<p>The token for the next set of results, or <code>null</code> if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCertificateProvidersResponse:
    out: ListCertificateProvidersResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificateProviders") is not None:
        import capo_iot.types.certificate_providers

        out["certificate_providers"] = (
            capo_iot.types.certificate_providers._deserialize_json(
                data["certificateProviders"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
