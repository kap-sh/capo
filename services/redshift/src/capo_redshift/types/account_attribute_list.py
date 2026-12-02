"""Generated from Smithy shape ``com.amazonaws.redshift#AccountAttributeList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.account_identity_configuration
    import capo_redshift.types.attribute_list


class AccountAttributeList(TypedDict, closed=True):
    account_attributes: NotRequired["capo_redshift.types.attribute_list.AttributeList"]
    """<p>A list of attributes assigned to an account.</p>"""
    identity_configuration: NotRequired[
        "capo_redshift.types.account_identity_configuration.AccountIdentityConfiguration"
    ]
    """<p>The account-level identity configuration. Account-level settings are the default for provisioned clusters and Redshift Serverless namespaces in the Region that don't override them.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: AccountAttributeList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "account_attributes" in value:
        import capo_redshift.types.attribute_list

        capo_redshift.types.attribute_list.serialize_query(
            value["account_attributes"], pairs, f"{key_prefix}AccountAttributes"
        )
    if "identity_configuration" in value:
        import capo_redshift.types.account_identity_configuration

        capo_redshift.types.account_identity_configuration.serialize_query(
            value["identity_configuration"], pairs, f"{key_prefix}IdentityConfiguration"
        )


def deserialize_query(el: Element) -> AccountAttributeList:
    out: AccountAttributeList = {}  # type: ignore[typeddict-item]
    child_account_attributes = el.find("AccountAttributes")
    if child_account_attributes is not None:
        import capo_redshift.types.attribute_list

        out["account_attributes"] = (
            capo_redshift.types.attribute_list.deserialize_query(
                child_account_attributes
            )
        )
    child_identity_configuration = el.find("IdentityConfiguration")
    if child_identity_configuration is not None:
        import capo_redshift.types.account_identity_configuration

        out["identity_configuration"] = (
            capo_redshift.types.account_identity_configuration.deserialize_query(
                child_identity_configuration
            )
        )
    return out
