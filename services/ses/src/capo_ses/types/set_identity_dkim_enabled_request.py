"""Generated from Smithy shape ``com.amazonaws.ses#SetIdentityDkimEnabledRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.enabled
    import capo_ses.types.identity


class SetIdentityDkimEnabledRequest(TypedDict, closed=True):
    identity: "capo_ses.types.identity.Identity"
    """<p>The identity for which DKIM signing should be enabled or disabled.</p>"""
    dkim_enabled: "capo_ses.types.enabled.Enabled"
    """<p>Sets whether DKIM signing is enabled for an identity. Set to <code>true</code> to enable DKIM signing for this identity; <code>false</code> to disable it. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SetIdentityDkimEnabledRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}Identity", str(value["identity"])))
    pairs.append(
        (f"{key_prefix}DkimEnabled", "true" if value["dkim_enabled"] else "false")
    )
