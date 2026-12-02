"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyAccountAttributesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.account_identity_configuration


class ModifyAccountAttributesResult(TypedDict, closed=True):
    identity_configuration: NotRequired[
        "capo_redshift.types.account_identity_configuration.AccountIdentityConfiguration"
    ]
    """<p>The account's identity configuration after the change.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: ModifyAccountAttributesResult, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "identity_configuration" in value:
        import capo_redshift.types.account_identity_configuration

        capo_redshift.types.account_identity_configuration.serialize_query(
            value["identity_configuration"], pairs, f"{key_prefix}IdentityConfiguration"
        )


def deserialize_query(el: Element) -> ModifyAccountAttributesResult:
    out: ModifyAccountAttributesResult = {}  # type: ignore[typeddict-item]
    child_identity_configuration = el.find("IdentityConfiguration")
    if child_identity_configuration is not None:
        import capo_redshift.types.account_identity_configuration

        out["identity_configuration"] = (
            capo_redshift.types.account_identity_configuration.deserialize_query(
                child_identity_configuration
            )
        )
    return out
