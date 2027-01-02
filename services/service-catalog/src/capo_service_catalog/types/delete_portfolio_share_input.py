"""Generated from Smithy shape ``com.amazonaws.servicecatalog#DeletePortfolioShareInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.accept_language
    import capo_service_catalog.types.account_id
    import capo_service_catalog.types.id
    import capo_service_catalog.types.organization_node


class DeletePortfolioShareInput(TypedDict, closed=True):
    accept_language: NotRequired[
        "capo_service_catalog.types.accept_language.AcceptLanguage"
    ]
    """<p>The language code.</p> <ul> <li> <p> <code>jp</code> - Japanese</p> </li> <li> <p> <code>zh</code> - Chinese</p> </li> </ul>"""
    portfolio_id: "capo_service_catalog.types.id.Id"
    """<p>The portfolio identifier.</p>"""
    account_id: NotRequired["capo_service_catalog.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID.</p>"""
    organization_node: NotRequired[
        "capo_service_catalog.types.organization_node.OrganizationNode"
    ]
    """<p>The organization node to whom you are going to stop sharing.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeletePortfolioShareInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    out["PortfolioId"] = value["portfolio_id"]
    if "account_id" in value:
        out["AccountId"] = value["account_id"]
    if "organization_node" in value:
        import capo_service_catalog.types.organization_node

        out["OrganizationNode"] = (
            capo_service_catalog.types.organization_node._serialize_aws_json_1_1(
                value["organization_node"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeletePortfolioShareInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    out["PortfolioId"] = value["portfolio_id"]
    if "account_id" in value:
        out["AccountId"] = value["account_id"]
    if "organization_node" in value:
        import capo_service_catalog.types.organization_node

        out["OrganizationNode"] = (
            capo_service_catalog.types.organization_node._serialize_cbor(
                value["organization_node"]
            )
        )
    return out
