"""Generated from Smithy shape ``com.amazonaws.sts#webIdentityTokenAudienceListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sts.types.web_identity_token_audience_string_type

webIdentityTokenAudienceListType: TypeAlias = list[
    "capo_sts.types.web_identity_token_audience_string_type.webIdentityTokenAudienceStringType"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: webIdentityTokenAudienceListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: webIdentityTokenAudienceListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
