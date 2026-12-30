"""Generated from Smithy shape ``com.amazonaws.ses#BouncedRecipientInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ses.types.bounced_recipient_info

BouncedRecipientInfoList: TypeAlias = list[
    "capo_ses.types.bounced_recipient_info.BouncedRecipientInfo"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: BouncedRecipientInfoList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.bounced_recipient_info

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.bounced_recipient_info.serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def serialize_query_flat(
    value: BouncedRecipientInfoList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.bounced_recipient_info

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.bounced_recipient_info.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
