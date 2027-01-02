"""Generated from Smithy shape ``com.amazonaws.ses#BulkEmailDestinationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ses.types.bulk_email_destination

BulkEmailDestinationList: TypeAlias = list[
    "capo_ses.types.bulk_email_destination.BulkEmailDestination"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: BulkEmailDestinationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.bulk_email_destination

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.bulk_email_destination._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: BulkEmailDestinationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.bulk_email_destination

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.bulk_email_destination._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
