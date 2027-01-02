"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#DeleteSocialConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.catalog
    import capo_partnercentral_marketing.types.client_token
    import capo_partnercentral_marketing.types.social_connection_identifier


class DeleteSocialConnectionRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_marketing.types.catalog.Catalog"
    """Catalog the connection belongs to."""
    identifier: "capo_partnercentral_marketing.types.social_connection_identifier.SocialConnectionIdentifier"
    """Identifier or ARN of the social connection to delete."""
    client_token: NotRequired[
        "capo_partnercentral_marketing.types.client_token.ClientToken"
    ]
    """Idempotency token."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteSocialConnectionRequest) -> dict:
    out: dict = {}
    import capo_partnercentral_marketing.types.catalog

    out["Catalog"] = capo_partnercentral_marketing.types.catalog._serialize_cbor(
        value["catalog"]
    )
    out["Identifier"] = value["identifier"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out
