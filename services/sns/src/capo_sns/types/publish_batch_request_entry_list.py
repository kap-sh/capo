"""Generated from Smithy shape ``com.amazonaws.sns#PublishBatchRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sns.types.publish_batch_request_entry

PublishBatchRequestEntryList: TypeAlias = list[
    "capo_sns.types.publish_batch_request_entry.PublishBatchRequestEntry"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: PublishBatchRequestEntryList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sns.types.publish_batch_request_entry

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_sns.types.publish_batch_request_entry._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: PublishBatchRequestEntryList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sns.types.publish_batch_request_entry

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_sns.types.publish_batch_request_entry._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
